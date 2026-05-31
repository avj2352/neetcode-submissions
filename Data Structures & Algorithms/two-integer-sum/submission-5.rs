impl Solution {
    pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32> {
    // init map
    let mut visited: HashMap<i32, usize> = HashMap::new();
    
    // first pass
    for (k, &n) in nums.iter().enumerate() {
        visited.insert(n, k);
    }

    // second pass
    for (k, &n) in nums.iter().enumerate() {
        let diff = target - n;
        if let Some(&j) = visited.get(&diff) {
            if j != k {
                return vec![k as i32, j as i32];
            }
        }
    }
    // default - no matches
    vec![]

    }
}
