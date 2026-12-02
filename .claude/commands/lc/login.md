---
description: 登录 LeetCode（浏览器登录或手动粘贴 Cookie）
argument-hint: [--method browser|cookie] [--site leetcode.com|leetcode.cn]
---

```bash
python scripts/sync_and_test.py login $ARGUMENTS
```

这一步是交互式的：浏览器方式会弹出窗口，由用户自己完成登录，不要代替用户输入账号密码；Cookie 方式在终端提示输入 `csrftoken` 和 `LEETCODE_SESSION`，提醒用户直接粘贴到终端，不要贴到聊天里。跑完汇报登录是否成功。
