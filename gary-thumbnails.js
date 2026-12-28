// Gary thumbnails. Goes in its own new file, next to the auto poster. Run garyThumbs once.
// It never posts videos. It only sets thumbnails, and only on Gary.
function garyThumbs() {
  if (!ScriptApp.getProjectTriggers().some(t => t.getHandlerFunction() === 'garyThumbs')) {
    ScriptApp.newTrigger('garyThumbs').timeBased().everyMinutes(15).create();
  }
  const files = 'https://raw.githubusercontent.com/LoreLoop11/shorts-videos/';
  const mine = (YouTube.Channels.list('contentDetails', { mine: true }).items || [])[0];
  if (!mine || mine.id !== 'UC_SRf0w04Yt8FF5hBw2Q1FQ') throw new Error('Not signed in to Gary. Nothing was changed.');
  const uploads = YouTube.PlaylistItems.list('snippet', { playlistId: mine.contentDetails.relatedPlaylists.uploads, maxResults: 50 }).items || [];
  const store = PropertiesService.getScriptProperties();
  const list = JSON.parse(UrlFetchApp.fetch(files + 'main/gary-queue.json?t=' + Date.now()).getContentText());
  list.forEach(v => {
    const key = 'thumb:' + v.id;
    if (v.id === 'cut-the-rope' || store.getProperty(key)) return; // first one was added by hand
    if (!v.thumbnail || !v.thumbnail.startsWith(files)) return;
    const up = uploads.find(u => u.snippet.title === v.title);
    if (!up) return;
    const id = up.snippet.resourceId.videoId;
    const video = (YouTube.Videos.list('status', { id: id }).items || [])[0];
    if (!video || video.status.uploadStatus !== 'processed') { console.log('Still processing: ' + v.title); return; }
    try {
      YouTube.Thumbnails.set(id, UrlFetchApp.fetch(v.thumbnail).getBlob());
      store.setProperty(key, new Date().toISOString());
      console.log('Thumbnail set: ' + v.title);
    } catch (e) { console.log('Thumbnail failed: ' + v.title + ' | ' + e.message); }
  });
  console.log('Done.');
}
