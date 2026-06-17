// ── State ──────────────────────────────────────────
let currentUser = null;
let darkMode = false;

// ── Init ───────────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  if (document.getElementById('login-form')) return; // login page
  loadUser().then(() => {
    const page = document.body.dataset.page;
    if (page === 'dashboard') initDashboard();
    else if (page === 'khs') initKHS();
    else if (page === 'krs') initKRS();
    else if (page === 'transkrip') initTranskrip();
    else if (page === 'kehadiran') initKehadiran();
    else if (page === 'jadwal') initJadwal();
    else if (page === 'kurikulum') initKurikulum();
    else if (page === 'pengumuman') initPengumuman();
    else if (page === 'biodata') initBiodata();
  });
  initTopbar();
  initSidebar();
  darkMode = localStorage.getItem('dark') === '1';
  if (darkMode) document.body.classList.add('dark');
  const tog = document.getElementById('dark-toggle');
  if (tog) tog.checked = darkMode;
});

// ── Auth ───────────────────────────────────────────
async function loadUser() {
  try {
    const res = await fetch('/api/me');
    if (!res.ok) { window.location.href = '/login'; return; }
    currentUser = await res.json();
    updateUserUI();
  } catch (e) { console.error(e); }
}

function updateUserUI() {
  if (!currentUser) return;
  const initials = currentUser.nama.split(' ').map(w => w[0]).slice(0, 2).join('');
  document.querySelectorAll('.user-avatar, .user-avatar-sm').forEach(el => el.textContent = initials);
  document.querySelectorAll('.user-menu-name').forEach(el => el.textContent = currentUser.nama);
  document.querySelectorAll('.user-menu-nim').forEach(el => el.textContent = currentUser.nim);
  document.querySelectorAll('.sidebar-user-name').forEach(el => el.textContent = currentUser.nama);
  document.querySelectorAll('.sidebar-user-nim').forEach(el => el.textContent = currentUser.nim);
}

// ── Topbar ─────────────────────────────────────────
function initTopbar() {
  const menuBtn = document.getElementById('user-menu-btn');
  const dropdown = document.getElementById('user-dropdown');
  if (menuBtn && dropdown) {
    menuBtn.addEventListener('click', e => { e.stopPropagation(); dropdown.classList.toggle('open'); });
    document.addEventListener('click', () => dropdown.classList.remove('open'));
  }
  const togEl = document.getElementById('dark-toggle');
  if (togEl) togEl.addEventListener('change', () => {
    darkMode = togEl.checked;
    document.body.classList.toggle('dark', darkMode);
    localStorage.setItem('dark', darkMode ? '1' : '0');
  });
}

function initSidebar() {
  const ham = document.getElementById('hamburger');
  const sidebar = document.getElementById('sidebar');
  if (ham && sidebar) ham.addEventListener('click', () => sidebar.classList.toggle('open'));
  document.addEventListener('click', e => {
    if (sidebar && !sidebar.contains(e.target) && ham && !ham.contains(e.target))
      sidebar.classList.remove('open');
  });
}

// ── Toast ──────────────────────────────────────────
function toast(msg, type = 'info') {
  const icons = { success: '✅', error: '❌', info: 'ℹ️' };
  const el = document.createElement('div');
  el.className = `toast ${type}`;
  el.innerHTML = `<span>${icons[type] || ''}</span><span>${msg}</span>`;
  let tc = document.getElementById('toast-container');
  if (!tc) { tc = document.createElement('div'); tc.id = 'toast-container'; tc.className = 'toast-container'; document.body.appendChild(tc); }
  tc.appendChild(el);
  setTimeout(() => el.remove(), 3500);
}

// ── Dashboard ──────────────────────────────────────
async function initDashboard() {
  const s = currentUser;
  if (!s) return;
  setEl('dash-name', s.nama);
  setEl('dash-nim', s.nim);
  setEl('dash-angkatan', s.angkatan);
  setEl('dash-prodi', s.prodi);
  setEl('dash-batas', s.batas_studi);
  setEl('dash-ipk', s.ipk);
  setEl('dash-sks', s.total_sks_lulus || s.sks_lulus);
  setEl('dash-semester', 'Semester ' + s.semester_aktif);
  setEl('dash-dosen-pa', s.dosen_pa);
  setEl('hero-nama', s.nama);
  setEl('hero-nim', s.nim);
  setEl('hero-prodi', s.prodi);
  setEl('hero-angkatan', s.angkatan);
  setEl('hero-batas', s.batas_studi);
  setEl('kpi-ipk', s.ipk);
  setEl('kpi-semester', s.semester_aktif);
  // Load recent KHS for chart
  const khs = await apiFetch('/api/khs');
  if (khs) {
    const total_sks = khs.reduce((a, b) => a + b.sks_lulus, 0);
    setEl('kpi-sks', total_sks);
    renderIPKChart(khs);
    renderSemTable(khs);
  }
  const pengumuman = await apiFetch('/api/pengumuman');
  if (pengumuman) renderDashPengumuman(pengumuman.slice(0, 3));
}

function renderIPKChart(khs) {
  const el = document.getElementById('ipk-chart');
  if (!el) return;
  const sems = khs.map(s => `Sem ${s.semester}`);
  const ips = khs.map(s => s.ip);
  const maxIP = 4;
  const W = 300, H = 140, pad = 30;
  const xStep = (W - pad * 2) / Math.max(sems.length - 1, 1);
  const points = ips.map((ip, i) => ({ x: pad + i * xStep, y: H - pad - ((ip / maxIP) * (H - pad * 2)) }));
  const polyline = points.map(p => `${p.x},${p.y}`).join(' ');
  const area = `M ${points[0].x},${H - pad} ` + points.map(p => `L ${p.x},${p.y}`).join(' ') + ` L ${points[points.length-1].x},${H-pad} Z`;
  el.innerHTML = `<svg viewBox="0 0 ${W} ${H}" style="width:100%;height:140px">
    <defs><linearGradient id="ipkGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#1a4f8a" stop-opacity=".3"/><stop offset="100%" stop-color="#1a4f8a" stop-opacity="0"/></linearGradient></defs>
    <path d="${area}" fill="url(#ipkGrad)"/>
    <polyline points="${polyline}" fill="none" stroke="#1a4f8a" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>
    ${points.map((p, i) => `
      <circle cx="${p.x}" cy="${p.y}" r="4" fill="#1a4f8a" stroke="#fff" stroke-width="2"/>
      <text x="${p.x}" y="${p.y - 8}" text-anchor="middle" font-size="9" fill="#64748b">${ips[i]}</text>
      <text x="${p.x}" y="${H - 6}" text-anchor="middle" font-size="9" fill="#94a3b8">${sems[i]}</text>
    `).join('')}
    <line x1="${pad}" y1="${pad}" x2="${pad}" y2="${H-pad}" stroke="#e2e8f0" stroke-width="1"/>
    <line x1="${pad}" y1="${H-pad}" x2="${W-pad}" y2="${H-pad}" stroke="#e2e8f0" stroke-width="1"/>
  </svg>`;
}

function renderSemTable(khs) {
  const el = document.getElementById('sem-table-body');
  if (!el) return;
  el.innerHTML = khs.map(s => `
    <tr>
      <td><strong>Semester ${s.semester}</strong></td>
      <td class="text-muted">${s.tahun_akademik}</td>
      <td>${s.sks_tempuh}</td>
      <td>${s.sks_lulus}</td>
      <td><strong class="${s.ip >= 3.5 ? 'nilai-A' : s.ip >= 3.0 ? 'nilai-B' : 'nilai-C'}">${s.ip}</strong></td>
      <td><span class="badge ${s.ip >= 3.0 ? 'badge-success' : s.ip >= 2.5 ? 'badge-warning' : 'badge-danger'}">${s.ip >= 3.5 ? 'Sangat Baik' : s.ip >= 3.0 ? 'Baik' : s.ip >= 2.5 ? 'Cukup' : 'Kurang'}</span></td>
    </tr>
  `).join('');
}

function renderDashPengumuman(list) {
  const el = document.getElementById('dash-pengumuman');
  if (!el) return;
  el.innerHTML = list.map(p => {
    const d = new Date(p.tanggal);
    const months = ['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Ags','Sep','Okt','Nov','Des'];
    return `<div class="peng-item">
      <div class="peng-date"><div class="day">${d.getDate()}</div><div class="month">${months[d.getMonth()]}</div></div>
      <div>
        <div class="peng-title">${p.judul}</div>
        <div class="peng-excerpt">${p.isi.substring(0, 80)}...</div>
        <div class="peng-meta">
          <span class="badge ${p.penting ? 'badge-danger' : 'badge-neutral'}">${p.kategori}</span>
        </div>
      </div>
    </div>`;
  }).join('');
}

// ── KHS ─────────────────────────────────────────────
async function initKHS() {
  const khs = await apiFetch('/api/khs');
  if (!khs) return;
  renderSemTabs(khs, 'sem-tabs', renderKHSTable);
  renderKHSTable(khs[khs.length - 1]);
}

function renderSemTabs(khs, containerId, callback) {
  const el = document.getElementById(containerId);
  if (!el) return;
  el.innerHTML = khs.map((s, i) => `
    <button class="sem-tab ${i === khs.length - 1 ? 'active' : ''}" onclick="selectSemTab(this, ${i})">${s.tahun_akademik}</button>
  `).join('');
  el._khs = khs;
  el._callback = callback;
}

function selectSemTab(btn, idx) {
  const parent = btn.parentElement;
  parent.querySelectorAll('.sem-tab').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  if (parent._callback && parent._khs) parent._callback(parent._khs[idx]);
}

function renderKHSTable(sem) {
  if (!sem) return;
  setEl('khs-sem-title', `Semester ${sem.semester} — ${sem.tahun_akademik}`);
  setEl('khs-sks-tempuh', sem.sks_tempuh);
  setEl('khs-sks-lulus', sem.sks_lulus);
  setEl('khs-ip', sem.ip);
  const tbody = document.getElementById('khs-tbody');
  if (!tbody) return;
  tbody.innerHTML = sem.matakuliah.map((mk, i) => `
    <tr>
      <td>${i + 1}</td>
      <td><strong>${mk.kode}</strong></td>
      <td>${mk.nama}</td>
      <td class="text-center">${mk.sks}</td>
      <td class="text-center">${mk.nilai_angka}</td>
      <td class="text-center"><span class="${nilaiClass(mk.nilai_huruf)}">${mk.nilai_huruf}</span></td>
      <td class="text-center">${mk.bobot}</td>
      <td class="text-center">${(mk.bobot * mk.sks).toFixed(1)}</td>
    </tr>
  `).join('');
  animProgress('khs-ip-bar', (sem.ip / 4) * 100);
}

// ── KRS ─────────────────────────────────────────────
async function initKRS() {
  const krs = await apiFetch('/api/krs');
  if (!krs) return;
  setEl('krs-tahun', krs.tahun_akademik);
  setEl('krs-semester', krs.semester);
  setEl('krs-status', krs.status);
  setEl('krs-tanggal', krs.tanggal_pengisian);
  const totalSKS = krs.matakuliah.reduce((a, b) => a + b.sks, 0);
  setEl('krs-total-mk', krs.matakuliah.length);
  setEl('krs-total-sks', totalSKS);
  const statusEl = document.getElementById('krs-status-badge');
  if (statusEl) {
    statusEl.textContent = krs.status;
    statusEl.className = `badge ${krs.status === 'Disetujui' ? 'badge-success' : krs.status === 'Pending' ? 'badge-warning' : 'badge-danger'}`;
  }
  const tbody = document.getElementById('krs-tbody');
  if (tbody) tbody.innerHTML = krs.matakuliah.map((mk, i) => `
    <tr>
      <td>${i + 1}</td>
      <td><strong>${mk.kode}</strong></td>
      <td>${mk.nama}</td>
      <td class="text-center">${mk.sks}</td>
      <td>${mk.hari}</td>
      <td>${mk.jam}</td>
      <td>${mk.ruang}</td>
      <td class="text-muted" style="font-size:12px">${mk.dosen}</td>
    </tr>
  `).join('');
}

// ── TRANSKRIP ───────────────────────────────────────
async function initTranskrip() {
  const data = await apiFetch('/api/transkrip');
  if (!data) return;
  const s = data.student;
  setEl('tr-nama', s.nama); setEl('tr-nim', s.nim);
  setEl('tr-prodi', s.prodi); setEl('tr-fakultas', s.fakultas || 'Teknik');
  setEl('tr-angkatan', s.angkatan); setEl('tr-jenjang', s.jenjang || 'S1');
  setEl('tr-total-sks', data.total_sks); setEl('tr-ipk', data.ipk);

  // group by semester
  const grouped = {};
  data.matakuliah.forEach(mk => {
    if (!grouped[mk.semester]) grouped[mk.semester] = [];
    grouped[mk.semester].push(mk);
  });
  const tbody = document.getElementById('tr-tbody');
  if (!tbody) return;
  let rows = '', no = 1;
  Object.keys(grouped).sort((a,b) => a-b).forEach(sem => {
    rows += `<tr><td colspan="7" style="background:var(--bg);font-size:11px;font-weight:700;color:var(--muted);padding:8px 14px;text-transform:uppercase;letter-spacing:.5px">Semester ${sem}</td></tr>`;
    grouped[sem].forEach(mk => {
      rows += `<tr>
        <td>${no++}</td><td><strong>${mk.kode}</strong></td>
        <td>${mk.nama}</td>
        <td class="text-center">${mk.sks}</td>
        <td class="text-center">${mk.nilai_angka}</td>
        <td class="text-center"><span class="${nilaiClass(mk.nilai_huruf)}">${mk.nilai_huruf}</span></td>
        <td class="text-center">${mk.bobot}</td>
      </tr>`;
    });
  });
  tbody.innerHTML = rows;
}

// ── KEHADIRAN ───────────────────────────────────────
async function initKehadiran() {
  const data = await apiFetch('/api/kehadiran');
  if (!data) return;
  const tbody = document.getElementById('kehadiran-tbody');
  if (!tbody) return;
  tbody.innerHTML = data.map((k, i) => {
    const cls = k.persen >= 80 ? 'green' : k.persen >= 75 ? 'amber' : 'red';
    const badgeClass = k.persen >= 80 ? 'badge-success' : k.persen >= 75 ? 'badge-warning' : 'badge-danger';
    return `<tr>
      <td>${i + 1}</td>
      <td><strong>${k.kode}</strong></td>
      <td>${k.matakuliah}</td>
      <td class="text-center">${k.total_pertemuan}</td>
      <td class="text-center text-success fw-bold">${k.hadir}</td>
      <td class="text-center text-warning fw-bold">${k.izin}</td>
      <td class="text-center text-danger fw-bold">${k.alpha}</td>
      <td style="min-width:120px">
        <div style="display:flex;align-items:center;gap:8px">
          <div class="progress-wrap" style="flex:1"><div class="progress-fill ${cls}" style="width:0%" data-w="${k.persen}"></div></div>
          <span class="badge ${badgeClass}" style="flex-shrink:0">${k.persen}%</span>
        </div>
      </td>
    </tr>`;
  }).join('');
  setTimeout(() => {
    document.querySelectorAll('.progress-fill[data-w]').forEach(el => { el.style.width = el.dataset.w + '%'; });
  }, 100);
  // Summary
  const avgPersen = (data.reduce((a, b) => a + b.persen, 0) / data.length).toFixed(1);
  setEl('had-avg', avgPersen + '%');
  setEl('had-mk', data.length);
  const danger = data.filter(k => k.persen < 75).length;
  setEl('had-danger', danger);
}

// ── JADWAL ──────────────────────────────────────────
async function initJadwal() {
  const data = await apiFetch('/api/jadwal');
  if (!data) return;
  const days = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat'];
  const grouped = {};
  days.forEach(d => grouped[d] = []);
  data.forEach(j => { if (grouped[j.hari]) grouped[j.hari].push(j); });
  const el = document.getElementById('jadwal-grid');
  if (!el) return;
  el.innerHTML = days.map(day => `
    <div class="schedule-day">
      <div class="schedule-day-header">${day}</div>
      ${grouped[day].length ? grouped[day].map(j => `
        <div class="schedule-item">
          <div class="schedule-time">⏰ ${j.jam}</div>
          <div class="schedule-mk">${j.matakuliah}</div>
          <div class="schedule-meta">
            <div>📍 ${j.ruang}</div>
            <div>👤 ${j.dosen}</div>
            <div><span class="badge badge-primary" style="font-size:10px">${j.sks} SKS</span></div>
          </div>
        </div>
      `).join('') : '<div class="empty-day">Tidak ada kuliah</div>'}
    </div>
  `).join('');
}

// ── KURIKULUM ───────────────────────────────────────
async function initKurikulum() {
  const data = await apiFetch('/api/kurikulum');
  if (!data) return;
  setEl('kur-prodi', data.prodi);
  setEl('kur-total-sks', data.total_sks);
  const el = document.getElementById('kurikulum-groups');
  if (!el) return;
  el.innerHTML = data.kelompok.map((grp, gi) => `
    <div class="card mb-4">
      <div class="card-header" style="cursor:pointer" onclick="toggleGroup(${gi})">
        <div class="card-title">
          <span>${grp.nama}</span>
          <span class="badge badge-primary">${grp.matakuliah.length} MK</span>
        </div>
        <span class="badge badge-info">${grp.sks} SKS</span>
      </div>
      <div id="kur-group-${gi}" class="table-responsive">
        <table>
          <thead><tr><th>No</th><th>Kode</th><th>Mata Kuliah</th><th class="text-center">SKS</th><th class="text-center">Semester</th></tr></thead>
          <tbody>${grp.matakuliah.map((mk, i) => `
            <tr><td>${i+1}</td><td><strong>${mk.kode}</strong></td><td>${mk.nama}</td><td class="text-center">${mk.sks}</td><td class="text-center">Sem. ${mk.semester}</td></tr>
          `).join('')}</tbody>
        </table>
      </div>
    </div>
  `).join('');
}

function toggleGroup(gi) {
  const el = document.getElementById(`kur-group-${gi}`);
  if (el) el.style.display = el.style.display === 'none' ? '' : 'none';
}

// ── PENGUMUMAN ──────────────────────────────────────
async function initPengumuman() {
  const data = await apiFetch('/api/pengumuman');
  if (!data) return;
  const el = document.getElementById('pengumuman-list');
  if (!el) return;
  el.innerHTML = data.map(p => {
    const d = new Date(p.tanggal);
    const months = ['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Ags','Sep','Okt','Nov','Des'];
    const katClass = { Akademik:'badge-primary', Ujian:'badge-danger', Kegiatan:'badge-info', Keuangan:'badge-warning', Beasiswa:'badge-success' };
    return `<div class="peng-item">
      <div class="peng-date"><div class="day">${d.getDate()}</div><div class="month">${months[d.getMonth()]}</div></div>
      <div style="flex:1">
        <div class="peng-title">${p.penting ? '🔴 ' : ''}${p.judul}</div>
        <div class="peng-excerpt">${p.isi}</div>
        <div class="peng-meta">
          <span class="badge ${katClass[p.kategori] || 'badge-neutral'}">${p.kategori}</span>
          ${p.penting ? '<span class="badge badge-danger">Penting</span>' : ''}
        </div>
      </div>
    </div>`;
  }).join('');
}

// ── BIODATA ─────────────────────────────────────────
async function initBiodata() {
  const s = currentUser;
  if (!s) return;
  const fields = ['nama','nim','angkatan','prodi','fakultas','jenjang','batas_studi','dosen_pa','alamat','telp','email'];
  fields.forEach(f => {
    const el = document.getElementById(`bio-${f}`);
    if (el) el.value = s[f] || '';
  });
}

async function ubahPassword() {
  const lama = document.getElementById('pwd-lama').value;
  const baru = document.getElementById('pwd-baru').value;
  const konfirm = document.getElementById('pwd-konfirm').value;
  if (!lama || !baru) { toast('Isi semua field password', 'error'); return; }
  if (baru !== konfirm) { toast('Password baru tidak cocok', 'error'); return; }
  if (baru.length < 6) { toast('Password minimal 6 karakter', 'error'); return; }
  const res = await fetch('/api/ubah-password', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ password_lama: lama, password_baru: baru })
  });
  const data = await res.json();
  if (data.success) {
    toast('Password berhasil diubah', 'success');
    closeModal('pwd-modal');
    document.getElementById('pwd-lama').value = '';
    document.getElementById('pwd-baru').value = '';
    document.getElementById('pwd-konfirm').value = '';
  } else {
    toast(data.message || 'Gagal mengubah password', 'error');
  }
}

// ── Login Page ──────────────────────────────────────
async function doLogin() {
  const nim = document.getElementById('login-nim').value.trim();
  const pwd = document.getElementById('login-pwd').value;
  const errEl = document.getElementById('login-error');
  const btn = document.getElementById('login-btn');
  if (!nim || !pwd) { showLoginError('NIM dan password wajib diisi'); return; }
  btn.textContent = 'Masuk...'; btn.disabled = true;
  try {
    const res = await fetch('/login', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ nim, password: pwd })
    });
    const data = await res.json();
    if (data.success) { window.location.href = '/dashboard'; }
    else { showLoginError(data.message || 'NIM atau password salah'); }
  } catch (e) { showLoginError('Gagal terhubung ke server'); }
  finally { btn.textContent = 'Masuk'; btn.disabled = false; }
}

function showLoginError(msg) {
  const el = document.getElementById('login-error');
  if (el) { el.textContent = msg; el.style.display = 'block'; }
}

document.addEventListener('keydown', e => {
  if (e.key === 'Enter' && document.getElementById('login-form')) doLogin();
});

// ── Modal ───────────────────────────────────────────
function openModal(id) { document.getElementById(id)?.classList.add('open'); }
function closeModal(id) { document.getElementById(id)?.classList.remove('open'); }

// ── Helpers ─────────────────────────────────────────
function setEl(id, val) { const el = document.getElementById(id); if (el) el.textContent = val ?? '—'; }
async function apiFetch(url) {
  try { const r = await fetch(url); if (!r.ok) return null; return await r.json(); } catch { return null; }
}
function nilaiClass(h) {
  if (!h) return '';
  if (h.startsWith('A')) return 'nilai-A';
  if (h.startsWith('B')) return 'nilai-B';
  if (h.startsWith('C')) return 'nilai-C';
  if (h.startsWith('D')) return 'nilai-D';
  return '';
}
function animProgress(id, pct) {
  const el = document.getElementById(id);
  if (!el) return;
  const cls = pct >= 87.5 ? 'green' : pct >= 75 ? 'blue' : pct >= 62.5 ? 'amber' : 'red';
  el.className = `progress-fill ${cls}`;
  setTimeout(() => el.style.width = pct + '%', 100);
}
function printPage() { window.print(); }
