/**
 * API Client & Integration Layer for Career Planning System SMAN 3 Jakarta
 * Connects Frontend UI with Django REST Framework backend
 */

const API_BASE = window.location.origin.includes(':8000') ? '' : 'http://127.0.0.1:8000';

let activeStudentId = 1;
let activeUser = null;

// ================= AUTHENTICATION =================
async function apiLogin(username, password, role) {
  try {
    const res = await fetch(`${API_BASE}/api/auth/login/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username, password, role })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || 'Login gagal.');
    activeUser = data.user;
    if (data.user.student_id) activeStudentId = data.user.student_id;
    return { success: true, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAktivasi(nama, kelas, defaultPassword, newPassword) {
  try {
    const res = await fetch(`${API_BASE}/api/auth/aktivasi/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        nama,
        kelas,
        default_password: defaultPassword,
        new_password: newPassword
      })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || 'Aktivasi gagal.');
    return { success: true, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiSaveProfile(profileData) {
  try {
    const res = await fetch(`${API_BASE}/api/auth/profile/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ student_id: activeStudentId, ...profileData })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

// ================= ACADEMIC & RAPOR =================
async function apiGetRapor(studentId = activeStudentId) {
  try {
    const res = await fetch(`${API_BASE}/api/academic/rapor/?student_id=${studentId}`);
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiSaveRapor(raporList, studentId = activeStudentId) {
  try {
    const res = await fetch(`${API_BASE}/api/academic/rapor/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ student_id: studentId, rapor: raporList })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiSavePortofolio(itemType, itemData, studentId = activeStudentId) {
  try {
    const res = await fetch(`${API_BASE}/api/academic/portofolio/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ student_id: studentId, type: itemType, ...itemData })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

// ================= RIASEC ASSESSMENT =================
async function apiSubmitRiasec(scores, studentId = activeStudentId) {
  try {
    const res = await fetch(`${API_BASE}/api/assessment/submit/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ student_id: studentId, answers: scores })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

// ================= RECOMMENDATIONS & ROADMAP =================
async function apiGetTop5(studentId = activeStudentId) {
  try {
    const res = await fetch(`${API_BASE}/api/recommendations/top5/?student_id=${studentId}`);
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiGetRoadmap(studentId = activeStudentId) {
  try {
    const res = await fetch(`${API_BASE}/api/recommendations/roadmap/?student_id=${studentId}`);
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiSaveRoadmap(roadmapData, studentId = activeStudentId) {
  try {
    const res = await fetch(`${API_BASE}/api/recommendations/roadmap/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ student_id: studentId, ...roadmapData })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

// ================= GURU BK COUNSELING =================
async function apiGetBKStudents(query = '') {
  try {
    const res = await fetch(`${API_BASE}/api/counseling/students/?search=${encodeURIComponent(query)}`);
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiGetBKStudentDetail(studentId) {
  try {
    const res = await fetch(`${API_BASE}/api/counseling/student/${studentId}/detail/`);
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiSaveBKNote(studentId, catatan, jalur) {
  try {
    const res = await fetch(`${API_BASE}/api/counseling/notes/save/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ student_id: studentId, catatan, rekomendasi_jalur: jalur })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}
