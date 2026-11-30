-- ════════════════════════════════════════════════════════════════════════
-- RESET PASSWORD ADMIN — guru123
-- ════════════════════════════════════════════════════════════════════════
--
-- MASALAH:
-- Login admin gagal dengan "Username atau password salah" padahal
-- password yang dimasukkan sudah benar (admin / guru123).
--
-- PENYEBAB KEMUNGKINAN:
-- 1. Vercel belum deploy kode terbaru yang punya emergency bypass
-- 2. Password admin di database berubah / berbeda dari guru123
-- 3. Akun admin belum ada di database
--
-- SOLUSI:
-- Reset password admin di tabel Teacher ke SHA256 hash dari "guru123".
-- Setelah ini, login admin/guru123 akan work VIA DB (normal flow),
-- TANPA bergantung pada emergency bypass di kode.
--
-- CARA RUN:
-- 1. Buka Supabase Dashboard → SQL Editor → New Query
-- 2. Copy SEMUA isi file ini, paste di SQL Editor
-- 3. Klik Run
-- 4. Login dengan username: admin, password: guru123
-- ════════════════════════════════════════════════════════════════════════

-- ─── Cek data admin SEBELUM reset ───
SELECT
  id,
  username,
  name,
  role,
  subject,
  "kelasDiampu",
  LEFT(password, 20) || '...' AS password_preview,
  LENGTH(password) AS password_length,
  "isActive",
  "createdAt"
FROM "Teacher"
WHERE username = 'admin';
-- Expected: 1 row. password_length harusnya 64 (SHA256 hex).
-- Jika 0 rows → akun admin belum ada, jalankan BAGIAN B di bawah.

-- ════════════════════════════════════════════════════════════════════════
-- BAGIAN A: RESET PASSWORD (jika akun admin sudah ada)
-- ════════════════════════════════════════════════════════════════════════
-- SHA256 hash dari "guru123" = ae81343369944399b70de862dbe75536faa8e44c50ad0a312e380303173f4756
-- Password disimpan sebagai SHA256 hex (64 karakter) — sesuai dengan
-- crypto.createHash('sha256').update(password).digest('hex') di teacher/login API
--
-- CATATAN: Tabel Teacher TIDAK punya kolom updatedAt (hanya createdAt),
-- jadi kita HANYA update password dan isActive.

UPDATE "Teacher"
SET
  password = 'ae81343369944399b70de862dbe75536faa8e44c50ad0a312e380303173f4756',
  "isActive" = true
WHERE username = 'admin';

-- ─── Cek data admin SESUDAH reset ───
SELECT
  id,
  username,
  name,
  role,
  LEFT(password, 20) || '...' AS password_preview,
  LENGTH(password) AS password_length,
  "isActive"
FROM "Teacher"
WHERE username = 'admin';
-- Expected: password_preview = 'ae81343369944399...' (64 chars), isActive = true


-- ════════════════════════════════════════════════════════════════════════
-- BAGIAN B: INSERT ADMIN JIKA BELUM ADA
-- Jalankan HANYA jika BAGIAN A di atas tidak mengupdate row apapun
-- (artinya akun admin belum ada di DB). Hapus comment (-- ) di bawah.
-- ════════════════════════════════════════════════════════════════════════

-- INSERT INTO "Teacher" (id, username, password, name, role, subject, "kelasDiampu", "isActive", "createdAt")
-- VALUES (
--   'admin_main',
--   'admin',
--   'ae81343369944399b70de862dbe75536faa8e44c50ad0a312e380303173f4756',
--   'Administrator',
--   'admin',
--   'Informatika',
--   '7,8,9',
--   true,
--   NOW()
-- )
-- ON CONFLICT (username) DO UPDATE SET
--   password = EXCLUDED.password,
--   "isActive" = true;


-- ════════════════════════════════════════════════════════════════════════
-- VERIFIKASI AKHIR
-- ════════════════════════════════════════════════════════════════════════

-- Cek semua teacher dengan role admin atau username = admin
SELECT
  username,
  name,
  role,
  subject,
  "isActive",
  CASE
    WHEN password = 'ae81343369944399b70de862dbe75536faa8e44c50ad0a312e380303173f4756'
    THEN '✓ Password = guru123 (SHA256)'
    ELSE '✗ Password BUKAN guru123'
  END AS password_status
FROM "Teacher"
WHERE role = 'admin' OR username = 'admin'
ORDER BY username;
-- Expected: 1 row dengan password_status = '✓ Password = guru123 (SHA256)'

-- ════════════════════════════════════════════════════════════════════════
-- SETELAH RUN SQL INI:
-- 1. Buka aplikasi: https://sakola-staugustinelearningsystem.vercel.app
-- 2. Klik "Login Dashboard Guru"
-- 3. Username: admin
-- 4. Password: guru123
-- 5. Klik "Masuk" → harusnya berhasil masuk ke dashboard admin
-- ════════════════════════════════════════════════════════════════════════
