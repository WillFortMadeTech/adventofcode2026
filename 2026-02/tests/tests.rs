use solution::always_true;
use solution::always_false;

#[test]
fn test_returns_true() {
    assert!(always_true());
}

#[test]
fn test_returns_false() {
    assert!(!always_false());
}
