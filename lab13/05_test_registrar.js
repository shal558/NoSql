// 05_test_registrar.js
// Тесты для registrar13 (редактор рабочей коллекции)
// Запускать ПОД registrar13

print("=== ТЕСТЫ: registrar13 (роль studentRegistrar) ===");
db = db.getSiblingDB("university_lab13");

print("\n[+] Позитивный: чтение students");
try {
  const doc = db.students.findOne({ studentId: 1002 });
  print("  OK: " + (doc ? doc.name : "null"));
} catch (e) {
  print("  Ошибка: " + e);
}

print("\n[+] Позитивный: insert в students");
try {
  const res = db.students.insertOne({
    studentId: 1099,
    name: "TempStudent",
    group: "IS-99",
    year: 1
  });
  print("  OK: insertedId = " + res.insertedId);
} catch (e) {
  print("  Ошибка (неожиданно): " + e);
}

print("\n[+] Позитивный: update students");
try {
  const res = db.students.updateOne(
    { studentId: 1099 },
    { $set: { group: "IS-00" } }
  );
  print("  OK: matched = " + res.matchedCount + ", modified = " + res.modifiedCount);
} catch (e) {
  print("  Ошибка: " + e);
}

print("\n[+] Позитивный: remove (cleanup тестовой записи)");
try {
  const res = db.students.deleteOne({ studentId: 1099 });
  print("  OK: deleted = " + res.deletedCount);
} catch (e) {
  print("  Ошибка: " + e);
}

print("\n[-] Негативный: чтение grades");
try {
  db.grades.findOne({ studentId: 1001 });
  print("  ОШИБКА: grades доступны");
} catch (e) {
  print("  Ожидаемый отказ: " + e.codeName);
}

print("\n[-] Негативный: запись в grades");
try {
  db.grades.insertOne({ studentId: 9999, course: "Hack", grade: 100 });
  print("  ОШИБКА: insert в grades прошёл");
} catch (e) {
  print("  Ожидаемый отказ: " + e.codeName);
}

print("\n[-] Негативный: чтение audit_events");
try {
  db.audit_events.findOne();
  print("  ОШИБКА: audit_events доступны");
} catch (e) {
  print("  Ожидаемый отказ: " + e.codeName);
}

print("\n=== Тесты registrar13 завершены ===");
