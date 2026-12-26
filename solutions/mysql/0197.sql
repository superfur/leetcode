-- 197. 上升的温度
-- 自连接：w2 是 w1 的"昨天"当且仅当 w1.recordDate 恰好比 w2.recordDate 晚 1 天。
-- 不能按 id 或排序后的上一行比较——日期可能不连续，上一行不一定是昨天。
-- recordDate 唯一，所以每天最多匹配到一个昨天，再筛出温度更高的那天。
SELECT w1.id
FROM Weather w1
JOIN Weather w2
  ON w1.recordDate = DATE_ADD(w2.recordDate, INTERVAL 1 DAY)
WHERE w1.temperature > w2.temperature;
