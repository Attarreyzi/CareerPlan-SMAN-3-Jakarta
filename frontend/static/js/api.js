/**
 * API Client & Integration Layer for Career Planning System SMAN 3 Jakarta
 * Connects Frontend UI with Django REST Framework backend
 */

var API_BASE = '';
window.API_BASE = API_BASE;

var activeStudentId = parseInt((typeof sessionStorage !== 'undefined' && sessionStorage.getItem('activeStudentId')) || '184', 10);
window.activeStudentId = activeStudentId;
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

    // JIKA SERVER MENOLAK (HTTP 400 / 401: Password salah, username tidak terdaftar, dll.)
    if (!res.ok) {
      return { 
        success: false, 
        error: data.error || 'Kata sandi atau username salah. Silakan periksa kembali.' 
      };
    }

    // JIKA SERVER MENYETUJUI
    if (!data.require_activation) {
      activeUser = data.user;
      if (data.user && data.user.student_id) {
        activeStudentId = data.user.student_id;
        sessionStorage.setItem('activeStudentId', String(activeStudentId));
        window.activeStudentId = activeStudentId;
      }
    }
    return { success: true, data };
  } catch (err) {
    console.error('Koneksi autentikasi gagal:', err);
    return { 
      success: false, 
      error: 'Tidak dapat terhubung ke server CareerPlan. Muat ulang halaman dan coba lagi.'
    };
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

async function apiDeleteRaporSubject(mapelCode, studentId = activeStudentId) {
  try {
    const res = await fetch(`${API_BASE}/api/academic/rapor/`, {
      method: 'DELETE',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ student_id: studentId, mapel_code: mapelCode })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiGetPortofolio(studentId = activeStudentId) {
  try {
    const res = await fetch(`${API_BASE}/api/academic/portofolio/?student_id=${studentId}`);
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

async function apiDeletePortofolio(itemType, itemId) {
  try {
    const res = await fetch(`${API_BASE}/api/academic/portofolio/`, {
      method: 'DELETE',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ type: itemType, id: itemId })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

// ================= RIASEC ASSESSMENT =================
async function apiGetRiasecResult(studentId = activeStudentId) {
  try {
    const res = await fetch(`${API_BASE}/api/assessment/result/?student_id=${studentId}`);
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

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

// ================= AI CHATBOT KONSELOR (DeepSeek AI) =================
async function apiChatbot(question, studentContext = null) {
  try {
    const body = { question };
    if (studentContext) body.student_context = studentContext;
    const res = await fetch(`${API_BASE}/api/academic/chatbot/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body)
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

// ================= VALIDASI DOKUMEN AI (Gemini Vision) =================
async function apiValidateDocument(imageBase64, docType = 'rapor', targetSemester = null, existingSubjects = null) {
  try {
    const payload = { image: imageBase64, doc_type: docType };
    if (targetSemester !== null && targetSemester !== undefined) payload.target_semester = targetSemester;
    if (Array.isArray(existingSubjects) && existingSubjects.length > 0) payload.existing_subjects = existingSubjects;
    const res = await fetch(`${API_BASE}/api/academic/validate-document/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

// ================= ADMIN PORTAL INTEGRATION =================
async function apiAdminGetStudents() {
  try {
    const res = await fetch(`${API_BASE}/api/admin/students/`);
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminCreateStudent(studentData) {
  try {
    const res = await fetch(`${API_BASE}/api/admin/students/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(studentData)
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminUpdateStudent(studentData) {
  try {
    const res = await fetch(`${API_BASE}/api/admin/students/`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(studentData)
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminResetStudentPassword(studentId, newPassword = 'password123') {
  try {
    const res = await fetch(`${API_BASE}/api/admin/students/reset-password/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ student_id: studentId, new_password: newPassword })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminDeleteStudent(studentId) {
  try {
    const res = await fetch(`${API_BASE}/api/admin/students/`, {
      method: 'DELETE',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ student_id: studentId })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiImportStudentsExcel(file) {
  try {
    const formData = new FormData();
    formData.append('file', file);
    const res = await fetch(`${API_BASE}/api/admin/students/import-excel/`, {
      method: 'POST',
      body: formData
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminGetBKList() {
  try {
    const res = await fetch(`${API_BASE}/api/admin/bk/`);
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminCreateBK(bkData) {
  try {
    const res = await fetch(`${API_BASE}/api/admin/bk/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(bkData)
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminDeleteBK(bkId) {
  try {
    const res = await fetch(`${API_BASE}/api/admin/bk/`, {
      method: 'DELETE',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ bk_id: bkId })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminGetProdi() {
  try {
    const res = await fetch(`${API_BASE}/api/career/prodi/`);
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminCreateProdi(prodiData) {
  try {
    const res = await fetch(`${API_BASE}/api/career/prodi/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(prodiData)
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminDeleteProdi(prodiId) {
  try {
    const res = await fetch(`${API_BASE}/api/career/prodi/`, {
      method: 'DELETE',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ id: prodiId })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminGetReferensi() {
  try {
    const res = await fetch(`${API_BASE}/api/career/referensi/`);
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminCreateReferensi(refData) {
  try {
    const res = await fetch(`${API_BASE}/api/career/referensi/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(refData)
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminDeleteReferensi(refId) {
  try {
    const res = await fetch(`${API_BASE}/api/career/referensi/`, {
      method: 'DELETE',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ id: refId })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminGetQA() {
  try {
    const res = await fetch(`${API_BASE}/api/career/qa/`);
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminCreateQA(qaData) {
  try {
    const res = await fetch(`${API_BASE}/api/career/qa/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(qaData)
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}

async function apiAdminDeleteQA(qaId) {
  try {
    const res = await fetch(`${API_BASE}/api/career/qa/`, {
      method: 'DELETE',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ id: qaId })
    });
    const data = await res.json();
    return { success: res.ok, data };
  } catch (err) {
    return { success: false, error: err.message };
  }
}
