import time
import sys
import tracemalloc
from functools import wraps

def complexity_analyzer(func):
    """
    Generic decorator to measure and analyze time, space complexity, and performance.
    Displays results in Big O notation: O(1), O(n), O(n^2), etc.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Start memory tracking
        tracemalloc.start()
        
        # Memory before execution
        memory_before = sys.getsizeof(args) + sys.getsizeof(kwargs)
        
        # Time measurement
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        
        # Get memory stats
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # Memory after execution
        memory_after = sys.getsizeof(result)
        execution_time = end_time - start_time
        space_used = memory_after - memory_before
        
        # Get input size
        input_size = get_input_size(args)
        
        # Calculate Big O complexities
        time_complexity = calculate_time_complexity(execution_time, input_size)
        space_complexity = calculate_space_complexity(space_used, input_size)
        
        # Calculate performance metrics
        performance = calculate_performance(execution_time, space_used, input_size)
        
        # Display results
        print_analysis(func.__name__, input_size, execution_time, 
                      space_used, time_complexity, space_complexity, 
                      current, peak, performance)
        
        return result
    return wrapper


def get_input_size(args):
    """Extract input size from function arguments"""
    for arg in args:
        if hasattr(arg, '__len__') and not isinstance(arg, (str, bytes)):
            return len(arg)
    return 1


def calculate_time_complexity(execution_time, n):
    """
    Calculate time complexity in Big O notation based on execution time.
    """
    if n == 0:
        return "O(1)"
    
    # Threshold-based estimation
    time_per_operation = execution_time / n if n > 0 else 0
    
    # O(1) - Constant
    if execution_time < 0.00001:
        return "O(1)"
    
    # O(log n) - Logarithmic
    elif time_per_operation < 0.000001 and execution_time < n * 0.00001:
        return "O(log n)"
    
    # O(n) - Linear
    elif time_per_operation < 0.001 and execution_time < n * 0.01:
        return "O(n)"
    
    # O(n log n) - Linearithmic
    elif execution_time < (n * time.perf_counter()) * 0.1:
        return "O(n log n)"
    
    # O(n^2) - Quadratic
    elif execution_time < (n ** 2) * 0.00001:
        return "O(n^2)"
    
    # O(n^3) - Cubic
    elif execution_time < (n ** 3) * 0.000001:
        return "O(n^3)"
    
    # O(2^n) - Exponential
    else:
        return "O(2^n) or Higher"


def calculate_space_complexity(space_used, n):
    """
    Calculate space complexity in Big O notation based on memory usage.
    """
    if space_used == 0 or space_used < 100:
        return "O(1)"
    
    space_per_element = space_used / n if n > 0 else space_used
    
    # O(1) - Constant space
    if space_used < 1000:
        return "O(1)"
    
    # O(n) - Linear space
    elif space_per_element > 10:
        return "O(n)"
    
    # O(n^2) - Quadratic space
    elif space_used > (n ** 2) * 10:
        return "O(n^2)"
    
    # O(log n) - Logarithmic space
    elif space_used < n * 10:
        return "O(log n)"
    
    else:
        return "O(n)"


def calculate_performance(execution_time, space_used, input_size):
    """
    Calculate performance rating based on time and space efficiency.
    Returns a performance score and rating.
    """
    # Time efficiency score (lower is better)
    time_score = execution_time * 1000000  # Convert to microseconds
    
    # Space efficiency score (lower is better)
    space_score = space_used / 1024  # Convert to KB
    
    # Combined performance score
    # Weighing time 60% and space 40%
    combined_score = (time_score * 0.6) + (space_score * 0.4)
    
    # Performance rating
    if combined_score < 10:
        rating = "Excellent"
    elif combined_score < 50:
        rating = "Very Good"
    elif combined_score < 100:
        rating = "Good"
    elif combined_score < 500:
        rating = "Fair"
    else:
        rating = "Needs Optimization"
    
    # Throughput (operations per second)
    throughput = input_size / execution_time if execution_time > 0 else 0
    
    return {
        'score': combined_score,
        'rating': rating,
        'throughput': throughput,
        'time_score': time_score,
        'space_score': space_score
    }


def print_analysis(func_name, input_size, execution_time, space_used, 
                   time_complexity, space_complexity, current, peak, performance):
    """Pretty print the complexity analysis and performance metrics"""
    print("\n" + "="*70)
    print("COMPLEXITY & PERFORMANCE ANALYSIS: {}".format(func_name))
    print("="*70)
    print("Input Size (n):               {}".format(input_size))
    print("Execution Time:               {:.4f} ms ({:.2f} us)".format(execution_time * 1000, execution_time * 1000000))
    print("Space Used:                   {} bytes ({:.2f} KB)".format(space_used, space_used / 1024))
    print("Current Memory:               {:.2f} KB".format(current / 1024))
    print("Peak Memory:                  {:.2f} KB".format(peak / 1024))
    
    print("\nTIME COMPLEXITY:              {}".format(time_complexity))
    print("SPACE COMPLEXITY:             {}".format(space_complexity))
    
    print("\n" + "-"*70)
    print("PERFORMANCE METRICS:")
    print("-"*70)
    print("Performance Rating:           {}".format(performance['rating']))
    print("Performance Score:            {:.2f}".format(performance['score']))
    print("Throughput:                   {:.0f} ops/sec".format(performance['throughput']))
    print("Time Efficiency Score:        {:.2f} us".format(performance['time_score']))
    print("Space Efficiency Score:       {:.2f} KB".format(performance['space_score']))
    print("="*70 + "\n")
