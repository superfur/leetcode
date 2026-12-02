impl Solution {
    /// 151. 反转字符串中的单词
    /// 双指针从右往左扫描：先跳过空格找到一个单词的末尾，
    /// 再继续向左走到这个单词的开头，把这个单词写进结果。
    /// 因为是从右往左取词，写入的顺序就是反转后的顺序，单词之间补一个空格，
    /// 前导、尾随和连续的多余空格在"跳过空格"这一步里自然被丢掉。
    /// 下标用 i 表示"还没处理的前缀长度"（单词是 bytes[i..right]），避免 usize 减到负数。
    /// 输入只含 ASCII，按字节切片是安全的。时间 O(n)，空间 O(n)。
    pub fn reverse_words(s: String) -> String {
        let bytes = s.as_bytes();
        let mut result = String::with_capacity(s.len());
        let mut i = bytes.len();
        while i > 0 {
            while i > 0 && bytes[i - 1] == b' ' {
                i -= 1;
            }
            if i == 0 {
                break;
            }
            let right = i;
            while i > 0 && bytes[i - 1] != b' ' {
                i -= 1;
            }
            if !result.is_empty() {
                result.push(' ');
            }
            result.push_str(&s[i..right]);
        }
        result
    }
}
