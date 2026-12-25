console.log(flexibleRegex.test("+250788123456")); // true
console.log(flexibleRegex.test("0788123456"));     // true
console.log(flexibleRegex.test("788123456"));      // false (missing +250 or 0)