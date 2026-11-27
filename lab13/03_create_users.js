// 03_create_users.js
// Создание пользователей. Пароли задаются ИНТЕРАКТИВНО (passwordPrompt).
// НИКОГДА не храните пароли в файлах и не коммитьте их в Git.
// Запускать от имени администратора.

print("=== 03. Создание пользователей ===");
print("Пароли будут запрошены интерактивно. Вводите их локально и нигде не сохраняйте.");

db = db.getSiblingDB("university_lab13");

// Удаление пользователей при повторном запуске
try { db.dropUser("viewer13"); } catch (e) {}
try { db.dropUser("registrar13"); } catch (e) {}
try { db.dropUser("auditor13"); } catch (e) {}

// 1. viewer13 — роль studentViewer
db.createUser({
  user: "viewer13",
  pwd: passwordPrompt(),          // интерактивный ввод
  roles: [
    { role: "studentViewer", db: "university_lab13" }
  ]
});

// 2. registrar13 — роль studentRegistrar
db.createUser({
  user: "registrar13",
  pwd: passwordPrompt(),
  roles: [
    { role: "studentRegistrar", db: "university_lab13" }
  ]
});

// 3. auditor13 — роль eventAuditor
db.createUser({
  user: "auditor13",
  pwd: passwordPrompt(),
  roles: [
    { role: "eventAuditor", db: "university_lab13" }
  ]
});

print("Пользователи созданы:");
printjson(db.getUsers());
print("=== Пользователи готовы ===");
print("Для подключения используйте:");
print('  mongosh --host 127.0.0.1 --authenticationDatabase university_lab13 -u viewer13 -p');
print('  mongosh --host 127.0.0.1 --authenticationDatabase university_lab13 -u registrar13 -p');
print('  mongosh --host 127.0.0.1 --authenticationDatabase university_lab13 -u auditor13 -p');
