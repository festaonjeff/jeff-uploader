'use strict';
const $ = id => document.getElementById(id);
const PRIVACY = { PUBLIC_TO_EVERYONE: 'Everyone', MUTUAL_FOLLOW_FRIENDS: 'Friends', FOLLOWER_OF_CREATOR: 'Followers', SELF_ONLY: 'Only me' };
const LOGIN_ERRORS = {
  denied: 'TikTok was not connected because the authorization was cancelled.',
  state: 'The sign-in link expired. Please connect again.',
  token: 'TikTok could not complete the sign-in. Please connect again.',
};
let creator = null, file = null, duration = 0, objectUrl = '', busy = false;

async function api(path, options) {
  const r = await fetch(path, options);
  const j = await r.json().catch(() => ({ ok: false, error: 'The server did not respond correctly. Please try again.' }));
  if (!j.ok) { const e = new Error(j.error); e.code = j.code; throw e; }
  return j;
}
const mode = () => document.querySelector('input[name=mode]:checked').value;
const link = (text, href) => { const a = document.createElement('a'); a.textContent = text; a.href = href; a.target = '_blank'; a.rel = 'noopener'; return a; };

function refresh() {
  const post = mode() === 'post', disclose = $('disclose').checked;
  const own = disclose && $('own').checked, paid = disclose && $('paid').checked;
  $('postSettings').hidden = !post;
  $('draftNote').hidden = post;
  $('discloseBox').hidden = !disclose;
  for (const o of $('privacy').options) if (o.value === 'SELF_ONLY') o.disabled = paid;
  if (paid && $('privacy').value === 'SELF_ONLY') $('privacy').value = '';
  $('privacyWarn').textContent = paid ? 'Branded content visibility cannot be set to private.' : '';
  $('discloseLabel').textContent = paid ? 'Your video will be labeled as "Paid partnership".' : own ? 'Your video will be labeled as "Promotional content".' : '';
  $('discloseWarn').textContent = disclose && !own && !paid ? 'You need to indicate if your content promotes yourself, a third party, or both.' : '';
  $('count').textContent = $('caption').value.length;
  const music = link('Music Usage Confirmation', 'https://www.tiktok.com/legal/page/global/music-usage-confirmation/en');
  $('agree').replaceChildren("By posting, you agree to TikTok's ", ...(paid ? [link('Branded Content Policy', 'https://www.tiktok.com/legal/page/global/bc-policy/en'), ' and '] : []), music, '.');
  const max = creator ? creator.max_video_post_duration_sec : 0;
  const tooLong = post && max && duration > max;
  $('fileWarn').textContent = tooLong ? `This video is longer than your account allows (${Math.floor(max / 60)} min).` : '';
  $('send').textContent = post ? 'Post to TikTok' : 'Send to TikTok drafts';
  $('send').disabled = busy || !file || !duration || tooLong || (post && (!creator || !$('privacy').value || (disclose && !own && !paid)));
}

function showStatus(text, kind, progress) {
  $('status').hidden = false;
  $('status').className = 'status ' + (kind || '');
  $('statusText').textContent = text;
  $('bar').hidden = progress === undefined;
  if (progress !== undefined) $('bar').value = progress;
}

async function load() {
  let m;
  try { m = await api('/api/me'); }
  catch (e) {
    $('loading').hidden = true; $('signin').hidden = false;
    if (e.code !== 'not_connected') $('signinWarn').textContent = e.message;
    return;
  }
  $('loading').hidden = true; $('workspace').hidden = false;
  $('avatar').src = m.user.avatar; $('name').textContent = m.user.name;
  creator = m.creator || null;
  if (!creator) $('accountWarn').textContent = m.creatorError;
  else {
    $('username').textContent = '@' + creator.creator_username;
    for (const v of creator.privacy_level_options || []) $('privacy').add(new Option(PRIVACY[v] || v, v));
    for (const k of ['comment', 'duet', 'stitch']) {
      $(k).disabled = !!creator[k + '_disabled'];
      $(k).parentElement.classList.toggle('off', $(k).disabled);
      if ($(k).disabled) $(k).parentElement.title = 'Disabled in your TikTok settings';
    }
  }
  refresh();
}

function pick() {
  file = $('file').files[0] || null; duration = 0;
  if (objectUrl) URL.revokeObjectURL(objectUrl);
  $('preview').hidden = !file; $('fileInfo').textContent = '';
  if (file) {
    objectUrl = URL.createObjectURL(file);
    $('preview').src = objectUrl;
    if (!$('caption').value) $('caption').value = file.name.replace(/\.[^.]+$/, '').replace(/_/g, ' ');
  }
  refresh();
}

function sendChunk(job, index, blob, onProgress) {
  return new Promise((resolve, reject) => {
    const x = new XMLHttpRequest();
    x.open('PUT', '/api/chunk?i=' + index);
    x.setRequestHeader('X-Upload-Job', job);
    x.setRequestHeader('Content-Type', 'application/octet-stream');
    x.upload.onprogress = e => onProgress(e.loaded);
    x.onerror = () => reject(new Error('The connection was lost during the upload. Please try again.'));
    x.onload = () => {
      let j = {};
      try { j = JSON.parse(x.responseText); } catch { /* 아래에서 실패로 처리한다 */ }
      if (j.ok) resolve(); else reject(new Error(j.error || `Upload failed (HTTP ${x.status}).`));
    };
    x.send(blob);
  });
}

async function send() {
  const m = mode(), f = file;
  busy = true; refresh();
  try {
    showStatus('Preparing the upload…', '', 0);
    const disclose = $('disclose').checked;
    const job = await api('/api/init', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({
      mode: m, size: f.size, type: f.type, duration, title: $('caption').value, privacy: $('privacy').value,
      comment: $('comment').checked, duet: $('duet').checked, stitch: $('stitch').checked, aigc: $('aigc').checked,
      yourBrand: disclose && $('own').checked, brandedContent: disclose && $('paid').checked }) });
    for (let i = 0; i < job.total; i++) {
      const start = i * job.chunk, end = i === job.total - 1 ? f.size : start + job.chunk;
      await sendChunk(job.job, i, f.slice(start, end), n => {
        const p = Math.min(1, (start + n) / f.size);
        showStatus(`Uploading to TikTok… ${Math.round(p * 100)}%`, '', p);
      });
    }
    await waitFor(job.publishId, m);
  } catch (e) {
    showStatus(e.message, 'bad');
  }
  busy = false; refresh();
}

async function waitFor(id, m) {
  for (let n = 0; n < 100; n++) {   // 3초 간격 · 최대 5분
    const s = await api('/api/status?id=' + encodeURIComponent(id));
    if (s.status === 'PUBLISH_COMPLETE') return showStatus(m === 'post'
      ? `Posted to TikTok as @${creator.creator_username}. It may take a few minutes to appear on your profile.`
      : 'Your draft was posted from the TikTok app.', 'ok');
    if (s.status === 'SEND_TO_USER_INBOX') return showStatus('Sent to TikTok drafts. Open the TikTok app, tap the notification in your inbox, and finish editing and posting there.', 'ok');
    if (s.status === 'FAILED') throw new Error('TikTok could not process this video: ' + (s.reason || 'unknown reason').replace(/_/g, ' ') + '.');
    showStatus('Uploaded. TikTok is processing your video…');
    await new Promise(r => setTimeout(r, 3000));
  }
  showStatus('TikTok is still processing your video. It will appear on your profile when it is ready.');
}

$('preview').addEventListener('loadedmetadata', () => {
  const v = $('preview'); duration = v.duration;
  $('fileInfo').textContent = `${Math.floor(duration / 60)}:${String(Math.round(duration % 60)).padStart(2, '0')} · ${v.videoWidth}×${v.videoHeight} · ${(file.size / 1048576).toFixed(1)} MB`;
  refresh();
});
$('preview').addEventListener('error', () => { if (file) { duration = 0; refresh(); $('fileWarn').textContent = 'This file could not be read as a video.'; } });
$('file').addEventListener('change', pick);
$('send').addEventListener('click', send);
$('disconnect').addEventListener('click', async () => {
  try { await api('/api/disconnect', { method: 'POST' }); location.href = '/app/'; }
  catch (e) { $('accountWarn').textContent = e.message; }
});
for (const e of document.querySelectorAll('#workspace input:not([type=file]),#workspace select,#workspace textarea')) e.addEventListener('input', refresh);
for (const e of document.querySelectorAll('input[name=mode]')) e.addEventListener('change', () => { if (!busy) $('status').hidden = true; });
window.addEventListener('beforeunload', e => { if (busy) e.preventDefault(); });

const q = new URLSearchParams(location.search);
if (q.has('error')) $('signinWarn').textContent = LOGIN_ERRORS[q.get('error')] || LOGIN_ERRORS.token;
if (q.size) history.replaceState(null, '', '/app/');
load();
