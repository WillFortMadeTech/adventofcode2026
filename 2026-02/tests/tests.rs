use solution::calculate_distance;


#[test]
fn test_calculate_distance_parameterised() {
    let cases = vec![
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vbgyor", 35),
    ];

    for (input, expected) in cases {
        assert_eq!(calculate_distance(input), expected);
    }
}
