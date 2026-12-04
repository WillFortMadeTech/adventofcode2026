use solution::calculate_distance;


#[test]
fn test_calculate_distance_parameterised() {
    let cases = vec![
        ("testing", 7),
        ("hello", 5),
    ];

    for (input, expected) in cases {
        assert_eq!(calculate_distance(input), expected);
    }
}
