def bai_1():
    def sum_to_n(n): 
        """ 
        Tính tổng 1 + 2 + ... + n bằng đệ quy 
        """ 
        # Base case: n = 0 hoặc n = 1 
        if n == 0: 
            return 0 
        if n == 1: 
            return 1 
        
        # Recursive case: n + sum(1..n-1) 
        return n + sum_to_n(n - 1) 
    
    print("Với n=6 tổng =", sum_to_n(6), "[6*(6+1)/2=21]")
    print("\nVới n=10 tổng =", sum_to_n(10), "[10*(10+1)/2=55]")
    print("\nVới n=0 tổng =", sum_to_n(0), "[0*(0+1)/2=0]")
    print("\nVới n=1 tổng =", sum_to_n(1), "[1*(1+1)/2=1]")
    print("\nVới n=100 tổng =", sum_to_n(100), "[100*(100+1)/2=5050]")
    print("\nVới n=15 tổng =", sum_to_n(15), "[15*(15+1)/2=120]")
    print("\n=> Đúng với công thức n*(n+1)/2.")
    #Độ phức tạp:O(n)
    #Vì hàm gọi đệ quy n lần, mỗi lần gọi giảm n-1 và thực hiện 1 phép cộng/gán.

    def power(n, k):
        """
        Tính n^k bằng đệ quy
        """
        # Base case
        if k == 0:
            return 1
        if n == 0:
            return 0

        # Recursive case
        return n * power(n, k - 1)

    print("\n2^5 =", power(2, 5))
    print("\n3^4 =", power(3, 4))
    print("\n5^0 =", power(5, 0))
    print("\n17^11 =", power(17, 11))
    #Độ phức tạp: O(k)
    #Vì hàm gọi đệ quy k lần, mỗi lần gọi giảm k-1.

    def reverse_string(s): 
        """ 
        Đảo ngược chuỗi bằng đệ quy 
        """ 
        # Base case: Chuỗi rỗng hoặc 1 ký tự 
        if len(s) <= 1: 
            return s 
        # Recursive case: Đảo phần còn lại + ký tự đầu 
        return reverse_string(s[1:]) + s[0] 
    
    print("\nhello ->", reverse_string("hello"))    
    print("\npython ->", reverse_string("python"))
    print("\ncom my way ->", reverse_string("com my way"))   
    print("\na ->", reverse_string("a"))         
    print("\n'' ->", reverse_string(""))         
    #Độ phức tạp: O(n) 
    #Vì hàm đệ quy n lần với n = len(s) 

    def is_palindrome(s): 
        """ 
        Kiểm tra chuỗi có phải palindrome bằng đệ quy 
        """ 
        # Base case: chuỗi rỗng hoặc 1 ký tự 
        if len(s) <= 1: 
            return True 
        
        # So sánh ký tự đầu và cuối 
        if s[0] != s[-1]: 
            return False 
        
        # Recursive case: kiểm tra phần giữa 
        return is_palindrome(s[1:-1]) 
    
    print("racecar ->", is_palindrome("racecar"))  
    print("\nmadam ->", is_palindrome("madam"))      
    print("\nhello ->", is_palindrome("hello"))    
    print("\na ->", is_palindrome("a"))         
    print("\n'' ->", is_palindrome("") ) 
    print("\nabcba ->", is_palindrome("abcba"))
    print("\npython ->", is_palindrome("python"))
    print("\nnoon ->", is_palindrome("noon"))
    print("\nmaking my way ->", is_palindrome("making my way"))      
    #Độ phức tạp: O(n) 
    #Vì tối đa n/2 lần so sánh, vẫn là O(n).
bai_1()

def bai_2():
    def fibonacci_naive(n): 
        """ 
        Fibonacci đệ quy đơn giản - CHẬM 
        F(n) = F(n-1) + F(n-2) 
        F(0) = 0, F(1) = 1 
        """ 
        if n <= 1: 
            return n 
        return fibonacci_naive(n - 1) + fibonacci_naive(n - 2) 
     
    print("Fibonacci naive:") 
    print(fibonacci_naive(10))   
    print(fibonacci_naive(20))  # Chậm  
    print(fibonacci_naive(35))  # Rất chậm! Mất vài giây 
    #Độ phức tạp: O(2^n) - rất chậm 

    def fibonacci_memo(n, memo=None):
        if memo is None:
            memo = {}

        if n in memo:
            return memo[n]

        # Base case
        if n <= 1:
            memo[n] = n
            return n

        # Recursive case
        memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
        return memo[n]
    import time 
   
    print("\n--- So sánh hiệu suất ---") 
    
    start = time.time() 
    result1 = fibonacci_naive(30)  # Chỉ test n=30 vì 35 quá chậm 
    time1 = time.time() - start 
    print(f"Naive F(30) = {result1}, thời gian: {time1:.4f}s") 
    
    start = time.time() 
    result2 = fibonacci_memo(100)  # Có thể test với 100! 
    time2 = time.time() - start 
    print(f"Memo F(100) = {result2}, thời gian: {time2:.6f}s") 

    print(fibonacci_memo(10))
    print(fibonacci_memo(100))

    def fibonacci_iterative(n):
        # Base case
        if n <= 1:
            return n

        prev = 0
        curr = 1

        for i in range(2, n + 1):
            prev, curr = curr, prev + curr
        return curr

    print(fibonacci_iterative(10))
    print(fibonacci_iterative(100))
bai_2()

def bai_3():
    def merge_sort(arr):
        # Base case: mảng 0 hoặc 1 phần tử đã sắp xếp
        if len(arr) <= 1:
            return arr

        # Divide: chia đôi mảng
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        # Conquer: đệ quy sắp xếp 2 nửa
        left_sorted = merge_sort(left_half)
        right_sorted = merge_sort(right_half)

        # Combine: trộn 2 nửa đã sắp xếp
        return merge(left_sorted, right_sorted)

    def merge(left, right):
        """Trộn 2 mảng đã sắp xếp thành 1 mảng sắp xếp"""

        result = []
        i = j = 0

        # So sánh và chọn phần tử nhỏ hơn
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        # Thêm các phần tử còn lại (nếu có)
        result.extend(left[i:])
        result.extend(right[j:])

        return result

    # test
    arr = [64, 34, 25, 12, 22, 11, 90, 8, 3, 5, 1, 9, 2]

    print("Mảng ban đầu:", arr)
    print("Mảng sau khi sắp xếp:", merge_sort(arr))
    
    def phan_nang_cao():
        import time 
        import random 
        
        # Tạo mảng ngẫu nhiên 
        arr_small = [random.randint(1, 1000) for _ in range(100)] 
        arr_large = [random.randint(1, 10000) for _ in range(5000)] 
        
        # Đo thời gian với mảng nhỏ 
        start = time.time() 
        sorted_small = merge_sort(arr_small.copy())  # hoặc quick_sort 
        time_small = time.time() - start 
        print(f"Thời gian sắp xếp 100 phần tử: {time_small:.6f}s") 
        
        # Đo thời gian với mảng lớn 
        start = time.time() 
        sorted_large = merge_sort(arr_large.copy()) 
        time_large = time.time() - start 
        print(f"Thời gian sắp xếp 5000 phần tử: {time_large:.6f}s") 
    
        start = time.time() 
        sorted_builtin = sorted(arr_large) 
        time_builtin = time.time() - start 
        print(f"Thời gian Python sorted(): {time_builtin:.6f}s") 
    phan_nang_cao()
bai_3()



