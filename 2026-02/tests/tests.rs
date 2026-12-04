use solution::{calculate_distance, calculate_rearranged_distance};


#[test]
fn test_calculate_distance_parameterised() {
    let cases = vec![
        ("roygbv", 11),
        ("y", 2),
        ("b", 4),
    ];

    for (input, expected) in cases {
        assert_eq!(calculate_distance(input), expected);
    }
}

#[test]
fn test_rearranging(){
    let cases = vec![
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ];
    for (input, expected) in cases {
        assert_eq!(calculate_rearranged_distance(input), expected);
    }
}
