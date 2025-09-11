package main

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"log/slog"
	"os"
	"sync"
	"testing"
	"time"
)

// Go for Python Developers: A Comprehensive Guide

/*
Welcome, Pythonistas! 🐍 This file is a hands-on guide to learning Go.
We'll cover Go's core features and compare them to Python equivalents to get you
up to speed efficiently, using the latest and most idiomatic patterns.
*/

// --- 1. Project Structure & Tooling ---
/*
Go has a specific project structure. A typical Go project has a root directory with a go.mod file,
which manages dependencies (similar to Python's requirements.txt or pyproject.toml).

my-go-project/
├── go.mod
├── main.go
└── main_test.go // Test files live alongside the code they test.

- To start a new project: `go mod init my-go-project`
- To format your code: `go fmt ./...`
- To find potential issues: `go vet ./...`
- To run your code: `go run .`
- To run tests: `go test -v ./...`
*/

// --- 2. Packages and Imports ---
/*
Go code is organized into packages. The `main` package is special; it's the entry point for
executable programs. You import other packages using the `import` statement. Exported
names (functions, types, variables) from other packages start with a capital letter.

In Python:
import math
print(math.sqrt(16))

In Go, `math.Sqrt` is capitalized to show it's exported.
*/
func packagesExample() {
	fmt.Println("This is an example of using the fmt package.")
}

// --- 3. Variables and Types ---
/*
Go is a statically typed language, unlike Python's dynamic typing. You must declare the
type of a variable, but Go can often infer it for you.

In Python:
name = "Alice"  # string

In Go:
*/
func variablesExample() {
	// Long form (explicit type declaration)
	var name string = "Alice"

	// Short form (type inference) - most common and idiomatic
	age := 30
	height := 5.8
	isStudent := true

	// You can also declare constants
	const pi = 3.14159

	fmt.Printf("Name: %s, Age: %d, Height: %.2f, Student: %t\n", name, age, height, isStudent)
	fmt.Printf("Pi: %f\n", pi)
}

// --- 4. Data Structures ---
/*
Go has several built-in data structures.

- Arrays: Fixed-size collections of items of the same type.
- Slices: Dynamically-sized, flexible views of an array's elements. Much more common than arrays. (Like Python lists)
- Maps: Key-value pairs. (Like Python dictionaries)
*/
func dataStructuresExample() {
	// Slice (dynamic size) - This is what you'll use most of the time.
	names := []string{"Alice", "Bob", "Charlie"}
	names = append(names, "David") // Like Python's list.append()
	fmt.Println("Slice:", names)
	fmt.Println("Slice length:", len(names))
	fmt.Println("First two elements:", names[0:2])

	// Map (key-value pairs)
	person := make(map[string]int)
	person["age"] = 30
	person["id"] = 12345
	fmt.Println("Map:", person)

	// Deleting from a map
	delete(person, "id")

	// Checking for existence with the "comma ok" idiom
	age, ok := person["age"]
	if ok {
		fmt.Println("The age is:", age)
	} else {
		fmt.Println("Age key not found.")
	}
}

// --- 5. Control Flow ---
/*
Go's control flow is similar to Python's but with different syntax. No parentheses `()` are needed.
*/
func controlFlowExample() {
	// if/else
	age := 20
	if age >= 18 {
		fmt.Println("You are an adult.")
	} else {
		fmt.Println("You are a minor.")
	}

	// Go's only loop is the `for` loop, but it's very versatile.

	// 1. A complete for loop (like C's for)
	for i := 0; i < 3; i++ {
		fmt.Println("Standard for loop, i:", i)
	}

	// 2. A "while" loop
	j := 0
	for j < 3 {
		fmt.Println("While-style loop, j:", j)
		j++
	}

	// 3. An infinite loop
	// for { ... }

	// 4. A "for-each" range loop (like Python's `for name in names:`)
	names := []string{"Alice", "Bob"}
	for index, name := range names {
		fmt.Printf("Index: %d, Name: %s\n", index, name)
	}

	// switch statement
	day := "Sunday"
	switch day {
	case "Saturday", "Sunday":
		fmt.Println("It's the weekend! 🎉")
	default:
		fmt.Println("It's a weekday.")
	}
}

// --- 6. Functions ---
/*
Functions require types for parameters and return values. Go can also return multiple values,
a common pattern for returning a result and an error.
*/
func add(a, b int) int {
	return a + b
}

func swap(a, b string) (string, string) {
	return b, a
}

func functionsExample() {
	fmt.Println("Sum:", add(5, 10))
	x, y := swap("hello", "world")
	fmt.Println("Swapped:", x, y)
}

// --- 7. Structs, Methods, and Pointers ---
/*
Go's structs are collections of fields, like a simplified Python class. Methods are functions
that operate on a specific type (the receiver). Pointers are crucial for allowing methods to
modify the struct's state.

A pointer holds the memory address of a value. Using `*` is for pointers, `&` is for addresses.
*/
type Person struct {
	Name string
	Age  int
}

// greet() has a VALUE receiver. It operates on a COPY of the Person.
func (p Person) greet() {
	fmt.Printf("Hello, my name is %s and I am %d.\n", p.Name, p.Age)
}

// setAge() has a POINTER receiver (`*Person`). It operates on the ORIGINAL Person struct.
// This is the idiomatic way to write methods that modify the receiver.
func (p *Person) setAge(newAge int) {
	p.Age = newAge
}

func structsAndMethodsExample() {
	p := Person{Name: "Alice", Age: 30}
	p.greet()

	// Go automatically converts the value `p` to a pointer `&p` when calling a pointer receiver method.
	p.setAge(31)
	fmt.Println("Age was updated via pointer receiver.")
	p.greet()
}

// --- 8. Interfaces ---
/*
Interfaces specify behavior. A type "implements" an interface by implementing its methods.
There's no `implements` keyword; the satisfaction is implicit. This is Go's version of
polymorphism and is similar to Python's duck typing. "If it walks like a duck and quacks
like a duck, it's a duck."
*/
type Shape interface {
	Area() float64
}

type Rectangle struct {
	Width, Height float64
}

func (r Rectangle) Area() float64 {
	return r.Width * r.Height
}

type Circle struct {
	Radius float64
}

func (c Circle) Area() float64 {
	return 3.14159 * c.Radius * c.Radius
}

func printArea(s Shape) {
	fmt.Printf("Area of shape: %.2f\n", s.Area())
}

func interfacesExample() {
	r := Rectangle{Width: 10, Height: 5}
	c := Circle{Radius: 5}
	printArea(r)
	printArea(c)
}

// --- 9. Basic Error Handling ---
/*
Go handles errors by returning an `error` object as the last return value. This is a core
pattern. You check if `err` is `nil`. If it's not, you handle the error. No `try/except`.
*/
func mightFail() (string, error) {
	// To simulate a failure, change this to: return "", errors.New("a simulated failure")
	return "Success", nil
}

func errorHandlingExample() {
	result, err := mightFail()
	if err != nil {
		fmt.Println("An error occurred:", err)
		return
	}
	fmt.Println("The result was:", result)
}

// --- 10. Concurrency with Goroutines and Channels 🚀 ---
/*
Go was built for concurrency. Goroutines are lightweight threads, and channels are the
pipes that connect them, making concurrent code safer and more intuitive.
*/

// a. Goroutines and WaitGroups
func simpleConcurrencyExample() {
	var wg sync.WaitGroup // Waits for a collection of goroutines to finish.

	for i := 1; i <= 3; i++ {
		wg.Add(1) // Increment the WaitGroup counter.
		go func(workerID int) {
			defer wg.Done() // Decrement the counter when the goroutine completes.
			fmt.Printf("Worker %d starting\n", workerID)
			time.Sleep(time.Second)
			fmt.Printf("Worker %d done\n", workerID)
		}(i)
	}
	fmt.Println("Main: Waiting for workers...")
	wg.Wait() // Block until the counter is zero.
	fmt.Println("Main: All workers finished.")
}

// b. Worker Pools with Channels
func worker(id int, jobs <-chan int, results chan<- int) {
	for j := range jobs {
		fmt.Printf("worker %d processing job %d\n", id, j)
		time.Sleep(time.Second)
		results <- j * 2
	}
}

func workerPoolExample() {
	numJobs := 5
	jobs := make(chan int, numJobs)
	results := make(chan int, numJobs)

	for w := 1; w <= 3; w++ {
		go worker(w, jobs, results)
	}

	for j := 1; j <= numJobs; j++ {
		jobs <- j
	}
	close(jobs) // Close channel to signal workers no more jobs are coming.

	for a := 1; a <= numJobs; a++ {
		<-results // Wait for all results.
	}
	fmt.Println("All jobs processed.")
}

// c. The `select` Statement
func selectExample() {
	c1 := make(chan string)
	c2 := make(chan string)
	go func() { time.Sleep(1 * time.Second); c1 <- "one" }()
	go func() { time.Sleep(2 * time.Second); c2 <- "two" }()

	for i := 0; i < 2; i++ {
		select { // Blocks until one case is ready
		case msg1 := <-c1:
			fmt.Println("Received from c1:", msg1)
		case msg2 := <-c2:
			fmt.Println("Received from c2:", msg2)
		}
	}
}

// === LATEST & ADVANCED PATTERNS ===

// --- 11. Generics (Go 1.18+) ---
/*
Generics allow you to write functions and data structures that work with any of a set of types,
reducing code duplication without sacrificing type safety.
*/

// A "constraint" that allows any type that is an integer or a float.
type Number interface {
	int | int64 | float32 | float64
}

// [T Number] declares a type parameter T that must satisfy the Number constraint.
func SumNumbers[T Number](numbers []T) T {
	var sum T
	for _, number := range numbers {
		sum += number
	}
	return sum
}

func genericsExample() {
	fmt.Printf("Sum of ints: %d\n", SumNumbers([]int{1, 2, 3}))
	fmt.Printf("Sum of floats: %f\n", SumNumbers([]float64{1.1, 2.2, 3.3}))
}

// --- 12. Modern Error Handling (Go 1.13+) ---
/*
Go's `errors` package allows for more robust error handling. You can create custom error types
and check for specific errors using `errors.Is` and `errors.As`.
*/
type MyError struct {
	StatusCode int
	Message    string
}

func (e *MyError) Error() string {
	return fmt.Sprintf("status %d: %s", e.StatusCode, e.Message)
}

func mightFailAdvanced() error {
	return &MyError{StatusCode: 500, Message: "Internal Server Error"}
}

func modernErrorHandlingExample() {
	err := mightFailAdvanced()
	if err != nil {
		var myErr *MyError
		// Use errors.As to check if the error is of our specific type.
		if errors.As(err, &myErr) {
			fmt.Printf("Caught specific error. Status: %d, Message: %s\n", myErr.StatusCode, myErr.Message)
		} else {
			fmt.Println("Caught a generic error:", err)
		}
	}
}

// --- 13. Context 🕰️ ---
/*
The `context` package is fundamental for managing cancellations, timeouts, and passing
request-scoped values, especially in concurrent programs and web servers.
*/
func longRunningOperation(ctx context.Context) {
	select {
	case <-time.After(3 * time.Second):
		fmt.Println("Operation finished successfully.")
	case <-ctx.Done(): // Triggered if the context is canceled or times out.
		fmt.Println("Operation canceled:", ctx.Err())
	}
}

func contextExample() {
	// Create a context that will be automatically canceled after 2 seconds.
	ctx, cancel := context.WithTimeout(context.Background(), 2*time.Second)
	defer cancel() // Good practice to always call cancel.

	fmt.Println("Starting long operation (will time out)...")
	longRunningOperation(ctx)
}

// --- 14. Structured Logging with `slog` (Go 1.21+) 📝 ---
/*
Instead of `fmt.Println`, modern applications use structured logging (e.g., in JSON format)
to make logs easily searchable and analyzable.
*/
func structuredLoggingExample() {
	logger := slog.New(slog.NewJSONHandler(os.Stdout, nil))
	logger.Info(
		"User logged in successfully",
		"username", "Alice",
		"ip_address", "192.168.1.100",
	)
	logger.Error(
		"Failed to process payment",
		"error", "connection timed out",
		"user_id", "user-123",
	)
}

// --- 15. Working with JSON ⚙️ ---
/*
The `encoding/json` package provides excellent support for converting Go structs to/from JSON.
Struct tags (the `json:"..."` part) control the JSON field names.
*/
type User struct {
	ID       int    `json:"id"`
	Username string `json:"username"`
	Email    string `json:"email,omitempty"` // omitempty hides the field if it's empty
}

func jsonExample() {
	// Marshaling (Go struct to JSON)
	user := User{ID: 1, Username: "gopher"}
	jsonData, _ := json.Marshal(user)
	fmt.Println("Marshaled JSON:", string(jsonData))

	// Unmarshaling (JSON to Go struct)
	jsonString := `{"id":2,"username":"pythonista","email":"py@go.dev"}`
	var newUser User
	json.Unmarshal([]byte(jsonString), &newUser)
	fmt.Printf("Unmarshaled User: %+v\n", newUser)
}

// --- 16. Writing Tests ✅ ---
/*
Go has a built-in testing framework. Tests live in files ending with `_test.go` and are
run with `go test`. Below is what you would put in `main_test.go`.

--- File: main_test.go ---
package main

import "testing"

func TestSumNumbersGenerics(t *testing.T) {
	got := SumNumbers([]int{1, 2, 3})
	want := 6
	if got != want {
		t.Errorf("SumNumbers() = %d; want %d", got, want)
	}
}
--------------------------
*/
func testingInfo() {
	fmt.Println("See comment above for a test example. Run `go test -v` in your terminal.")
}

// --- 📝 Complete the following functions 📝 ---

// 1. Implemented with generics for type flexibility.
func sumSlice[T Number](numbers []T) T {
	var sum T
	for _, number := range numbers {
		sum += number
	}
	return sum
}

// 2. Implemented with generics and a constraint for ordered types.
func findLargest[T int | float64](numbers []T) (T, error) {
	if len(numbers) == 0 {
		var zero T
		return zero, errors.New("cannot find largest in an empty slice")
	}
	largest := numbers[0]
	for _, number := range numbers {
		if number > largest {
			largest = number
		}
	}
	return largest, nil
}

// 3. `createPerson` should take a name (string) and age (int) and return a Person struct.
func createPerson(name string, age int) Person {
	return Person{Name: name, Age: age}
}

// 4. `UpdateAge` should take a pointer to a Person struct and an integer for the new age.
func updateAge(p *Person, newAge int) {
	p.Age = newAge // Directly modifies the original struct via the pointer.
}

// 5. `CalculateTotalArea` should take a slice of Shapes and return the total area.
func calculateTotalArea(shapes []Shape) float64 {
	total := 0.0
	for _, s := range shapes {
		total += s.Area()
	}
	return total
}

// Helper function to make main's output cleaner.
func runSection(title string, f func()) {
	fmt.Printf("\n--- %s ---\n", title)
	f()
}

func main() {
	fmt.Println("--- 🚀 Go for Python Developers 🚀 ---")
	runSection("2. Packages", packagesExample)
	runSection("3. Variables", variablesExample)
	runSection("4. Data Structures", dataStructuresExample)
	runSection("5. Control Flow", controlFlowExample)
	runSection("6. Functions", functionsExample)
	runSection("7. Structs & Methods", structsAndMethodsExample)
	runSection("8. Interfaces", interfacesExample)
	runSection("9. Basic Error Handling", errorHandlingExample)
	runSection("10a. Concurrency: WaitGroup", simpleConcurrencyExample)
	runSection("10b. Concurrency: Worker Pool", workerPoolExample)
	runSection("10c. Concurrency: Select", selectExample)
	runSection("11. Generics", genericsExample)
	runSection("12. Modern Error Handling", modernErrorHandlingExample)
	runSection("13. Context", contextExample)
	runSection("14. Structured Logging", structuredLoggingExample)
	runSection("15. Working with JSON", jsonExample)
	runSection("16. Writing Tests", testingInfo)

	// --- Test your completed functions ---
	fmt.Println("\n--- 📝 Your Completed Functions 📝 ---")
	fmt.Println("Sum of slice:", sumSlice([]int{1, 2, 3, 4, 5}))

	largest, err := findLargest([]int{10, 4, 2, 88, 13})
	if err == nil {
		fmt.Println("Largest in slice:", largest)
	}

	person := createPerson("John Doe", 42)
	fmt.Println("Person created:", person)

	updateAge(&person, 43)
	fmt.Println("Person after age update:", person)

	shapes := []Shape{Rectangle{Width: 2, Height: 3}, Circle{Radius: 1}}
	fmt.Printf("Total area: %.2f\n", calculateTotalArea(shapes))
}