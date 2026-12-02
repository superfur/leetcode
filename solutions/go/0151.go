package main

import "strings"

// 151. 反转字符串中的单词
// 双指针从右往左扫描：先跳过空格找到一个单词的末尾 right，
// 再继续向左走到这个单词的开头，把这个单词写进结果。
// 因为是从右往左取词，写入的顺序就是反转后的顺序，单词之间补一个空格，
// 前导、尾随和连续的多余空格在"跳过空格"这一步里自然被丢掉。
// 时间 O(n)，空间 O(n)（Go 字符串不可变，无法原地做）。
func reverseWords(s string) string {
	var sb strings.Builder
	sb.Grow(len(s))
	i := len(s) - 1
	for i >= 0 {
		for i >= 0 && s[i] == ' ' {
			i--
		}
		if i < 0 {
			break
		}
		right := i
		for i >= 0 && s[i] != ' ' {
			i--
		}
		if sb.Len() > 0 {
			sb.WriteByte(' ')
		}
		sb.WriteString(s[i+1 : right+1])
	}
	return sb.String()
}
