// Выполнять в mongosh на локальном учебном экземпляре MongoDB.
db = db.getSiblingDB("lab14_monitoring");

print("PING");
printjson(db.runCommand({ ping: 1 }));

print("CONNECTIONS");
printjson(db.serverStatus().connections);

print("OPCOUNTERS");
printjson(db.serverStatus().opcounters);

print("ПЛАН ЗАПРОСА ДО ИНДЕКСА");
printjson(db.videos.find({
  source: "lab14_variant8",
  video_id: 25
}).explain("executionStats"));

print("СОЗДАНИЕ СОСТАВНОГО ИНДЕКСА");
db.videos.createIndex({ source: 1, video_id: 1 });

print("ПЛАН ЗАПРОСА ПОСЛЕ ИНДЕКСА");
printjson(db.videos.find({
  source: "lab14_variant8",
  video_id: 25
}).explain("executionStats"));
