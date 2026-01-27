import numpy as np
import matplotlib.pyplot as plt
from typing import Callable, Tuple
import os


class GradientDescent:
    def __init__(self, learning_rate: float = 0.01, max_iterations: int = 1000, 
                 tolerance: float = 1e-6):
        self.learning_rate = learning_rate
        self.max_iterations = max_iterations
        self.tolerance = tolerance
        self.history = {
            'params': [],
            'costs': [],
            'gradients': []
        }

    def optimize(self, cost_function: Callable, gradient_function: Callable, 
                 initial_params: np.ndarray) -> Tuple[np.ndarray, dict]:
        params = initial_params.copy()
        for iteration in range(self.max_iterations):
            cost = cost_function(params)
            gradient = gradient_function(params)
            self.history['params'].append(params.copy())
            self.history['costs'].append(cost)
            self.history['gradients'].append(gradient.copy())
            new_params = params - self.learning_rate * gradient
            if np.linalg.norm(new_params - params) < self.tolerance:
                print(f"Converged at iteration {iteration}")
                break
            params = new_params
            if iteration % 100 == 0:
                print(f"Iteration {iteration}: Cost = {cost:.6f}")
        return params, self.history


class LinearRegressionGD:
    def __init__(self, learning_rate: float = 0.01, max_iterations: int = 1000):
        self.learning_rate = learning_rate
        self.max_iterations = max_iterations
        self.theta = None
        self.cost_history = []

    def _compute_cost(self, X: np.ndarray, y: np.ndarray, theta: np.ndarray) -> float:
        m = len(y)
        predictions = X.dot(theta)
        cost = (1 / (2 * m)) * np.sum((predictions - y) ** 2)
        return cost

    def _compute_gradient(self, X: np.ndarray, y: np.ndarray, theta: np.ndarray) -> np.ndarray:
        m = len(y)
        predictions = X.dot(theta)
        gradient = (1 / m) * X.T.dot(predictions - y)
        return gradient

    def fit(self, X: np.ndarray, y: np.ndarray) -> 'LinearRegressionGD':
        m, n = X.shape
        X_bias = np.c_[np.ones((m, 1)), X]
        self.theta = np.zeros(n + 1)
        for iteration in range(self.max_iterations):
            cost = self._compute_cost(X_bias, y, self.theta)
            self.cost_history.append(cost)
            gradient = self._compute_gradient(X_bias, y, self.theta)
            self.theta = self.theta - self.learning_rate * gradient
            if iteration % 100 == 0:
                print(f"Iteration {iteration}: Cost = {cost:.6f}")
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        m = X.shape[0]
        X_bias = np.c_[np.ones((m, 1)), X]
        return X_bias.dot(self.theta)

    def plot_cost_history(self):
        plt.figure(figsize=(10, 6))
        plt.plot(self.cost_history)
        plt.xlabel('Iteration')
        plt.ylabel('Cost')
        plt.title('Cost Function over Iterations')
        plt.grid(True)
        plt.show()


def numerical_gradient(f: Callable, x: np.ndarray, epsilon: float = 1e-5) -> np.ndarray:
    grad = np.zeros_like(x)
    for i in range(len(x)):
        x_plus = x.copy()
        x_minus = x.copy()
        x_plus[i] += epsilon
        x_minus[i] -= epsilon
        grad[i] = (f(x_plus) - f(x_minus)) / (2 * epsilon)
    return grad


if __name__ == "__main__":
    print("=" * 70)
    print("GRADIENT DESCENT IMPLEMENTATION EXAMPLES")
    print("=" * 70)

    print("\n1. Minimizing a simple quadratic function: f(x) = x²")
    print("-" * 70)

    def quadratic_cost(x):
        return x[0] ** 2

    def quadratic_gradient(x):
        return np.array([2 * x[0]])

    gd = GradientDescent(learning_rate=0.1, max_iterations=100)
    optimal_x, history = gd.optimize(
        quadratic_cost,
        quadratic_gradient,
        np.array([10.0])
    )

    print(f"\nOptimal x: {optimal_x[0]:.6f}")
    print(f"Minimum value: {quadratic_cost(optimal_x):.6f}")

    print("\n\n2. Minimizing 2D Rosenbrock function")
    print("-" * 70)

    def rosenbrock(x):
        return (1 - x[0])**2 + 100 * (x[1] - x[0]**2)**2

    def rosenbrock_gradient(x):
        dx = -2 * (1 - x[0]) - 400 * x[0] * (x[1] - x[0]**2)
        dy = 200 * (x[1] - x[0]**2)
        return np.array([dx, dy])

    gd2 = GradientDescent(learning_rate=0.001, max_iterations=10000, tolerance=1e-6)
    optimal_xy, history2 = gd2.optimize(
        rosenbrock,
        rosenbrock_gradient,
        np.array([0.0, 0.0])
    )

    print(f"\nOptimal point: x={optimal_xy[0]:.6f}, y={optimal_xy[1]:.6f}")
    print(f"Minimum value: {rosenbrock(optimal_xy):.6f}")
    print(f"(True minimum is at (1, 1) with value 0)")

    print("\n\n3. Linear Regression with Gradient Descent")
    print("-" * 70)

    np.random.seed(42)
    X_train = 2 * np.random.rand(100, 1)
    y_train = 3 + 2 * X_train.flatten() + np.random.randn(100) * 0.5

    model = LinearRegressionGD(learning_rate=0.1, max_iterations=1000)
    model.fit(X_train, y_train)

    print(f"\nLearned parameters:")
    print(f"θ₀ (intercept): {model.theta[0]:.6f}")
    print(f"θ₁ (slope): {model.theta[1]:.6f}")
    print(f"(True values: θ₀=3.0, θ₁=2.0)")

    X_test = np.array([[0], [1], [2]])
    predictions = model.predict(X_test)
    print(f"\nPredictions for X=[0, 1, 2]: {predictions}")

    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    plt.scatter(X_train, y_train, alpha=0.5, label='Training data')
    X_line = np.linspace(0, 2, 100).reshape(-1, 1)
    y_line = model.predict(X_line)
    plt.plot(X_line, y_line, 'r-', linewidth=2, label='Fitted line')
    plt.xlabel('X')
    plt.ylabel('y')
    plt.title('Linear Regression Result')
    plt.legend()
    plt.grid(True)

    plt.subplot(1, 2, 2)
    plt.plot(model.cost_history)
    plt.xlabel('Iteration')
    plt.ylabel('Cost')
    plt.title('Cost Function over Iterations')
    plt.grid(True)

    plt.tight_layout()
    out_dir = os.path.dirname(__file__)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'gradient_descent_results.png')
    plt.savefig(out_path, dpi=150, bbox_inches='tight')
    print("\n✓ Visualization saved to 'gradient_descent_results.png'")

    print("\n\n4. Gradient Checking (Numerical vs Analytical)")
    print("-" * 70)

    test_point = np.array([2.0, 3.0])
    analytical_grad = rosenbrock_gradient(test_point)
    numerical_grad = numerical_gradient(rosenbrock, test_point)

    print(f"Point: {test_point}")
    print(f"Analytical gradient: {analytical_grad}")
    print(f"Numerical gradient:  {numerical_grad}")
    print(f"Difference: {np.linalg.norm(analytical_grad - numerical_grad):.10f}")

    print("\n" + "=" * 70)
    print("Examples completed successfully!")
    print("=" * 70)
