// 01_seed.js
// Создание учебной БД и синтетических данных
// Запускать от имени администратора (labadmin)

print("=== 01. Seed: создание БД university_lab13 и тестовых данных ===");

db = db.getSiblingDB("university_lab13");

// Очистка (на случай повторного запуска)
db.students.drop();
db.grades.drop();
db.audit_events.drop();

// Рабочая коллекция (students) — минимум 10 документов
db.students.insertMany([
  { studentId: 1001, name: "Aidar",    group: "IS-31", year: 3 },
  { studentId: 1002, name: "Dana",     group: "IS-32", year: 3 },
  { studentId: 1003, name: "Alina",    group: "IS-31", year: 3 },
  { studentId: 1004, name: "Bakhyt",   group: "IS-33", year: 2 },
  { studentId: 1005, name: "Camilla",  group: "IS-32", year: 3 },
  { studentId: 1006, name: "Dias",     group: "IS-31", year: 4 },
  { studentId: 1007, name: "Elena",    group: "IS-34", year: 2 },
  { studentId: 1008, name: "Farida",   group: "IS-32", year: 3 },
  { studentId: 1009, name: "Gani",     group: "IS-33", year: 4 },
  { studentId: 1010, name: "Hassan",   group: "IS-31", year: 3 },
  { studentId: 1011, name: "Indira",   group: "IS-34", year: 2 },
  { studentId: 1012, name: "Jasmin",   group: "IS-32", year: 3 }
]);

// Защищённая коллекция (grades) — доступ запрещён для ролей lab
db.grades.insertMany([
  { studentId: 1001, course: "NoSQL",          grade: 90, semester: "2026-fall" },
  { studentId: 1001, course: "Algorithms",     grade: 85, semester: "2026-fall" },
  { studentId: 1002, course: "NoSQL",          grade: 78, semester: "2026-fall" },
  { studentId: 1003, course: "Databases",      grade: 92, semester: "2026-fall" },
  { studentId: 1004, course: "NoSQL",          grade: 70, semester: "2026-fall" },
  { studentId: 1005, course: "Networks",       grade: 88, semester: "2026-fall" },
  { studentId: 1006, course: "NoSQL",          grade: 95, semester: "2026-fall" },
  { studentId: 1007, course: "OS",             grade: 81, semester: "2026-fall" },
  { studentId: 1008, course: "NoSQL",          grade: 76, semester: "2026-fall" },
  { studentId: 1009, course: "Security",       grade: 89, semester: "2026-fall" }
]);

// Журнал аудита
db.audit_events.insertMany([
  { event: "seed",        source: "lab",        ts: new Date(), user: "admin" },
  { event: "login",       source: "system",     ts: new Date(), user: "viewer13" },
  { event: "data_export", source: "registrar",  ts: new Date(), user: "registrar13" },
  { event: "role_check",  source: "lab",        ts: new Date(), user: "auditor13" }
]);

print("Коллекции созданы:");
printjson(db.getCollectionNames());
print("students: " + db.students.countDocuments());
print("grades:   " + db.grades.countDocuments());
print("audit_events: " + db.audit_events.countDocuments());
print("=== Seed завершён ===");
