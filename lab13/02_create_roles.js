// 02_create_roles.js
// Создание пользовательских ролей с минимальными привилегиями
// Запускать от имени администратора

print("=== 02. Создание ролей (least privilege) ===");

db = db.getSiblingDB("university_lab13");

// Удаление ролей при повторном запуске (если существуют)
try { db.dropRole("studentViewer"); } catch (e) {}
try { db.dropRole("studentRegistrar"); } catch (e) {}
try { db.dropRole("eventAuditor"); } catch (e) {}

// 1. viewer — только чтение рабочей коллекции students
db.createRole({
  role: "studentViewer",
  privileges: [
    {
      resource: { db: "university_lab13", collection: "students" },
      actions: ["find"]
    }
  ],
  roles: []
});

// 2. registrar (editor) — чтение + запись только students
//    (insert, update, remove) — без доступа к grades и audit_events
db.createRole({
  role: "studentRegistrar",
  privileges: [
    {
      resource: { db: "university_lab13", collection: "students" },
      actions: ["find", "insert", "update", "remove"]
    }
  ],
  roles: []
});

// 3. auditor — только чтение журнала audit_events
db.createRole({
  role: "eventAuditor",
  privileges: [
    {
      resource: { db: "university_lab13", collection: "audit_events" },
      actions: ["find"]
    }
  ],
  roles: []
});

print("Роли созданы:");
printjson(db.getRoles({ showPrivileges: true }));
print("=== Роли готовы ===");
