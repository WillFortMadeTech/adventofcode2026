public class SolverTests
{
    [Theory]
    [InlineData("..#..\n..#..")]
    public void Return_Pound_Positions(string input)
    {
        Assert.Equal(input, Solver.Find_Pounds(input));
    }
}
