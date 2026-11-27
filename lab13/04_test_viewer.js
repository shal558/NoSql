// 04_test_viewer.js
// Позитивные и негативные тесты для пользователя viewer13
// Запускать ПОД viewer13:
//   mongosh --host 127.0.0.1 --authenticationDatabase university_lab13 -u viewer13 -p scripts/04_test_viewer.js

print("=== ТЕСТЫ: viewer13 (роль studentViewer) ===");
db = db.getSiblingDB("university_lab13");

print("\n[+] Позитивный: чтение students (find)");
try {
  const doc = db.students.findOne({ studentId: 1001 });
  print("  Результат: " + (doc ? "OK — документ получен" : "документ не найден"));
  printjson(doc);
} catch (e) {
  print("  ОШИБКА (неожиданно): " + e);
}

print("\n[-] Негативный: insert в students (должен быть Unauthorized)");
try {
  db.students.insertOne({ studentId: 1099, name: "Test", group: "XX" });
  print("  ОШИБКА: insert прошёл (ожидался отказ)");
} catch (e) {
  print("  Ожидаемый отказ: " + e.codeName + " — " + e.message);
}

print("\n[-] Негативный: update students");
try {
  db.students.updateOne({ studentId: 1001 }, { $set: { name: "Hacked" } });
  print("  ОШИБКА: update прошёл");
} catch (e) {
  print("  Ожидаемый отказ: " + e.codeName);
}

print("\n[-] Негативный: чтение grades (защищённая коллекция)");
try {
  const g = db.grades.findOne({ studentId: 1001 });
  print("  ОШИБКА: grades доступны — " + tojson(g));
} catch (e) {
  print("  Ожидаемый отказ: " + e.codeName + " — " + e.message);
}

print("\n[-] Негативный: чтение audit_events");
try {
  const a = db.audit_events.findOne();
  print("  ОШИБКА: audit_events доступны");
} catch (e) {
  print("  Ожидаемый отказ: " + e.codeName);
}

print("\n=== Тесты viewer13 завершены ===");
