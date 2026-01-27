import numpy as np
from gradient_descent import GradientDescent, LinearRegressionGD


def example_1_simple_function():
    print("\nExample 1: Minimize f(x) = (x - 5)²")
    print("-" * 50)

    def cost(x):
        return (x[0] - 5) ** 2

    def gradient(x):
        return np.array([2 * (x[0] - 5)])

    optimizer = GradientDescent(learning_rate=0.1, max_iterations=50)

    result, history = optimizer.optimize(cost, gradient, np.array([0.0]))

    print(f"Optimal x: {result[0]:.6f} (should be 5.0)")
    print(f"Final cost: {cost(result):.6f} (should be 0.0)")
    print(f"Number of iterations: {len(history['costs'])}")


def example_2_linear_regression():
    print("\n\nExample 2: Linear Regression")
    print("-" * 50)

    X = np.array([[1], [2], [3], [4], [5]])
    y = np.array([3, 5, 7, 9, 11])

    model = LinearRegressionGD(learning_rate=0.01, max_iterations=500)
    model.fit(X, y)

    print(f"\nLearned equation: y = {model.theta[0]:.2f} + {model.theta[1]:.2f}x")
    print(f"Expected equation: y = 1.00 + 2.00x")

    X_new = np.array([[6], [7]])
    predictions = model.predict(X_new)
    print(f"\nPredictions for X=[6, 7]: {predictions}")


def example_3_multivariable():
    print("\n\nExample 3: 2D Function Minimization")
    print("-" * 50)

    def cost(params):
        x, y = params
        return x**2 + y**2

    def gradient(params):
        x, y = params
        return np.array([2*x, 2*y])

    optimizer = GradientDescent(learning_rate=0.1, max_iterations=100)
    result, history = optimizer.optimize(cost, gradient, np.array([10.0, 10.0]))

    print(f"Optimal point: x={result[0]:.6f}, y={result[1]:.6f}")
    print(f"Expected: x=0.0, y=0.0")
    print(f"Final cost: {cost(result):.10f}")


if __name__ == "__main__":
    print("=" * 50)
    print("SIMPLE GRADIENT DESCENT EXAMPLES")
    print("=" * 50)

    example_1_simple_function()
    example_2_linear_regression()
    example_3_multivariable()

    print("\n" + "=" * 50)
    print("All examples completed!")
    print("=" * 50)
