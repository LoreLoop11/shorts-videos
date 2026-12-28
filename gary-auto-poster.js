// Gary auto poster (@garywhat). Paste into script.new, add the "YouTube Data API v3" service,
// run "checkChannel" (posts nothing), then run "setup" once.
// It refuses to post to any channel except Gary.
// Every 15 minutes it checks the approved list and posts any video that is due.
const QUEUE = 'https://raw.githubusercontent.com/LoreLoop11/shorts-videos/main/gary-queue.json';
const CHANNEL = 'UC_SRf0w04Yt8FF5hBw2Q1FQ'; // @garywhat
const FILES = 'https://raw.githubusercontent.com/LoreLoop11/shorts-videos/';

function garyChannel() {
  const mine = (YouTube.Channels.list('snippet,contentDetails', { mine: true }).items || [])[0];
  if (!mine || mine.id !== CHANNEL) throw new Error('Wrong channel: signed in to ' + (mine ? mine.snippet.title : 'no channel') + ', not Gary. Nothing was posted.');
  return mine;
}

function checkChannel() {
  console.log('Connected to the right channel: ' + garyChannel().snippet.title);
}

function setup() {
  garyChannel();
  ScriptApp.getProjectTriggers().forEach(t => { if (t.getHandlerFunction() === 'postDue') ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('postDue').timeBased().everyMinutes(15).create();
  postDue();
}

function stop() {
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
}

function postDue() {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(1000)) return;
  try {
    try { finishThumbnails(); } catch (e) { console.log('Thumbnail check failed: ' + e.message); }
    const store = PropertiesService.getScriptProperties();
    const page = UrlFetchApp.fetch(QUEUE + '?t=' + Date.now(), { muteHttpExceptions: true });
    if (page.getResponseCode() === 404) { console.log('No Gary list yet, nothing to post.'); return; }
    const list = JSON.parse(page.getContentText());
    const next = list.find(v => !store.getProperty(v.id) && new Date(v.publish_after) <= new Date());
    if (!next) { console.log('Nothing to post right now.'); return; }
    if (![next.video, next.thumbnail].every(u => !u || u.startsWith(FILES))) throw new Error('Unexpected file address');

    const mine = garyChannel();
    console.log('Channel: ' + mine.snippet.title);
    let recent = [];
    try { recent = YouTube.PlaylistItems.list('snippet', { playlistId: mine.contentDetails.relatedPlaylists.uploads, maxResults: 50 }).items || []; }
    catch (e) { if (!/not ?found|cannot be found/i.test(e.message)) throw e; } // a new channel has no uploads list yet
    if (recent.some(i => i.snippet.title === next.title)) {
      store.setProperty(next.id, 'already on channel');
      console.log('Already on the channel, skipped: ' + next.title);
      return;
    }

    const file = UrlFetchApp.fetch(next.video).getBlob().setContentType('video/mp4');
    store.setProperty(next.id, 'started ' + new Date().toISOString()); // never post the same video twice
    let video;
    try {
      video = YouTube.Videos.insert({
        snippet: { title: next.title, description: next.description, tags: next.tags, categoryId: next.category },
        status: { privacyStatus: 'public', selfDeclaredMadeForKids: false }
      }, 'snippet,status', file);
    } catch (e) {
      if (/quota|uploadLimit|exceeded the number/i.test(e.message)) store.deleteProperty(next.id); // limit hit: try again later
      throw e;
    }
    store.setProperty(next.id, video.id);
    console.log('Posted: https://www.youtube.com/shorts/' + video.id);
    // The thumbnail is added by finishThumbnails() on a later run: a Short can lose it if it is set before processing ends.
  } finally { lock.releaseLock(); }
}

// Sets each thumbnail once, only after YouTube has finished processing the video.
// Runs by itself every 15 minutes with postDue. Covers the older Gary videos too.
function finishThumbnails(again) {
  garyChannel();
  const store = PropertiesService.getScriptProperties();
  JSON.parse(UrlFetchApp.fetch(QUEUE + '?t=' + Date.now()).getContentText()).forEach(v => {
    const id = store.getProperty(v.id), key = 'thumb:' + v.id;
    if (!id || !/^[\w-]{11}$/.test(id) || !v.thumbnail || !v.thumbnail.startsWith(FILES)) return;
    if ((store.getProperty(key) || v.id === 'cut-the-rope') && !again) return; // that one was added by hand
    const video = (YouTube.Videos.list('status', { id: id }).items || [])[0];
    if (!video || video.status.uploadStatus !== 'processed') { console.log('Still processing: ' + v.title); return; }
    try {
      YouTube.Thumbnails.set(id, UrlFetchApp.fetch(v.thumbnail).getBlob());
      store.setProperty(key, new Date().toISOString());
      console.log('Thumbnail set: ' + v.title);
    } catch (e) { console.log('Thumbnail failed: ' + v.title + ' | ' + e.message); }
  });
}

// Run this by hand to set every Gary thumbnail again.
function fixThumbnails() { finishThumbnails(true); }
