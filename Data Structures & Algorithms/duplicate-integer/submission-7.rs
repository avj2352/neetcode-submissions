use std::collections::HashSet;

impl Solution {
    pub fn has_duplicate(nums: Vec<i32>) -> bool {
        let mut visited: HashSet<i32> = HashSet::new();
        for n in &nums {
            if visited.contains(n) {
                return true;
            }
            visited.insert(*n);
        }

        false
    }
}
