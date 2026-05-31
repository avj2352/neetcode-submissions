impl Solution {
    pub fn is_anagram(s: String, t: String) -> bool {
        let mut char_map: HashMap<char, usize> = HashMap::new();

        for c in s.chars() {
            *char_map.entry(c).or_insert(0) += 1;
        }

        for x in t.chars() {
            *char_map.entry(x).or_insert(0) -= 1;
        }

        for v in char_map.values() {
            if *v != 0 {
                return false;
            }
        }

        true
    }
}
