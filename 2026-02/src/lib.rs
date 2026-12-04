pub fn calculate_distance(s: &str) -> usize {
    let pattern = "roygbv";
    let mut pointer = 0;
    let mut total = 0;

    for target in s.bytes(){
        let next = (pointer + 1) % pattern.len();
        let steps = match calculate_next_wrapping(pattern.as_bytes(), target, next){
            Some(steps) => steps + 1,
            None => 0
        };
        total += steps;
        pointer = (pointer + steps) % pattern.len();

    }
    total
}

fn calculate_next(pattern: &[u8], target: u8, ptr: usize) -> Option<usize> {
    if ptr >= pattern.len(){
        return None;
    }
    if pattern[ptr] == target{
        return Some(0);
    }
    calculate_next(pattern, target, ptr + 1).map(|n| n + 1)
}


fn calculate_next_wrapping(pattern: &[u8], target: u8, ptr: usize) -> Option<usize> {
    match calculate_next(pattern, target, ptr) { 
        Some(steps) => Some(steps),
        None =>{
            let steps_to_end = pattern.len() - ptr;
            calculate_next(pattern, target, 0).map(|n| n + steps_to_end)
        }
    }
}

pub fn rearrange(s: &str) -> String{
    let pattern = "roygbv".as_bytes();
    let mut remaining: Vec<u8> = s.bytes().collect();
    let mut pointer = 0;
    let mut result = String::new();

    while !remaining.is_empty(){
        let mut best_index = 0;
        let mut best_steps = 0;

        for (i, &c) in remaining.iter().enumerate(){
            let next = (pointer + 1) % pattern.len();
            let steps = calculate_next_wrapping(pattern, c, next)
                .map(|n| n + 1)
                .unwrap_or(0);
            if steps > best_steps {
                best_steps = steps;
                best_index = i;
            }
        }
        let chosen = remaining.remove(best_index);
        result.push(chosen as char);
        pointer = (pointer + best_steps) % pattern.len();
    }
    result
}

pub fn calculate_rearranged_distance(s: &str) -> usize {
    calculate_distance(&rearrange(s))
}
