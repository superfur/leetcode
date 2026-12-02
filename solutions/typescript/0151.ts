/**
 * 151. 反转字符串中的单词
 * 双指针从右往左扫描：先跳过空格找到一个单词的末尾 right，
 * 再继续向左走到这个单词的开头，把这个单词收进结果。
 * 因为是从右往左取词，收集的顺序就是反转后的顺序，最后用单个空格拼接，
 * 前导、尾随和连续的多余空格在"跳过空格"这一步里自然被丢掉。
 * 时间 O(n)，空间 O(n)（JS 字符串不可变，无法原地做）。
 */
function reverseWords(s: string): string {
    const words: string[] = [];
    let i = s.length - 1;
    while (i >= 0) {
        while (i >= 0 && s[i] === " ") i--;
        if (i < 0) break;
        const right = i;
        while (i >= 0 && s[i] !== " ") i--;
        words.push(s.slice(i + 1, right + 1));
    }
    return words.join(" ");
}

export default reverseWords;
