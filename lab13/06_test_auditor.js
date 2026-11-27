// 06_test_auditor.js
// Тесты для auditor13
// Запускать ПОД auditor13

print("=== ТЕСТЫ: auditor13 (роль eventAuditor) ===");
db = db.getSiblingDB("university_lab13");

print("\n[+] Позитивный: чтение audit_events");
try {
  const docs = db.audit_events.find().limit(3).toArray();
  print("  OK: получено документов = " + docs.length);
  printjson(docs);
} catch (e) {
  print("  Ошибка (неожиданно): " + e);
}

print("\n[-] Негативный: запись в audit_events");
try {
  db.audit_events.insertOne({ event: "hack", source: "test" });
  print("  ОШИБКА: insert прошёл");
} catch (e) {
  print("  Ожидаемый отказ: " + e.codeName);
}

print("\n[-] Негативный: чтение students");
try {
  db.students.findOne({ studentId: 1001 });
  print("  ОШИБКА: students доступны");
} catch (e) {
  print("  Ожидаемый отказ: " + e.codeName);
}

print("\n[-] Негативный: чтение grades");
try {
  db.grades.findOne();
  print("  ОШИБКА: grades доступны");
} catch (e) {
  print("  Ожидаемый отказ: " + e.codeName);
}

print("\n[-] Негативный: update / remove students");
try {
  db.students.updateOne({ studentId: 1001 }, { $set: { name: "X" } });
  print("  ОШИБКА: update прошёл");
} catch (e) {
  print("  Ожидаемый отказ: " + e.codeName);
}

print("\n=== Тесты auditor13 завершены ===");
