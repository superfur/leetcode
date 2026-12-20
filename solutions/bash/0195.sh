# 195. 第十行
# sed -n 关掉默认输出，'10p' 只打印第 10 行，'10q' 打印完立即退出，不再读剩下的文件。
# 文件不足 10 行时什么都不输出。
# 等价写法：awk 'NR == 10' file.txt；tail -n +10 file.txt | head -n 1
# （tail/head 写法在不足 10 行时同样输出空）
sed -n '10{p;q}' file.txt
