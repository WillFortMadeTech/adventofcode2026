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
