let numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

let even = numbers.filter(num => num % 2 === 0);
let odd = numbers.filter(num => num % 2 !== 0);

console.log("Even numbers:", even);
console.log("Odd numbers:", odd);