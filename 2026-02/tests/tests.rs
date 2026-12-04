use solution::calculate_distance;


#[test]
fn test_calculate_distance_parameterised() {
    let cases = vec![
        ("v", 5),
        ("y", 2),
        ("b", 4),
    ];

    for (input, expected) in cases {
        assert_eq!(calculate_distance(input), expected);
    }
}
