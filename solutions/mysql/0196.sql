-- 196. 删除重复的电子邮箱
-- 自连接：p1 与 p2 邮箱相同且 p1.id 更大，说明 p1 不是这个邮箱 id 最小的那行，删掉 p1。
-- 每个邮箱 id 最小的那行找不到 id 比它小的同邮箱行，所以会被保留。
-- MySQL 不允许在 DELETE 的子查询里直接读被删的表，用多表 DELETE 语法避开这个限制。
DELETE p1
FROM Person p1
JOIN Person p2
  ON p1.email = p2.email
 AND p1.id > p2.id;
