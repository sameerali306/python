// //some string method 
// let name="   sameer ali      "
// console.log(name.length);
// name=name.trim() //the trim method remove an unwanted space from the string
// console.log(name.length)
// let uppertext=name.toUpperCase()
// console.log(uppertext)
// let lowertext=name.toLowerCase()
// console.log(lowertext) 
// let slicetext=name.slice(0,3)//we can get the specific portion from the text
// console.log(slicetext)

// let age=22
// console.log(typeof age)
// let changeAge=22 + " " //we  change the number to the string type
// console.log(typeof changeAge);
// let changeName="23"//this change the string to the number type
// let number = Number(changeName);
// console.log(typeof number)

// let fname="sameer ali"
// let changeToNumber=Number(fname)
// console.log(typeof changeToNumber)

//string concatination
// let firstName="sameer"
// let lastName="ali"
// let fullName=firstName +" "+lastName
// console.log(fullName)

let num1="10"
let num2="12"
let finalNumber=+num1 + +num2
console.log(typeof finalNumber,finalNumber)

let name="sameer ali"
let age=22
// let aboutMe="my name is " +name +"my age is " +age
let aboutMe=`my name is ${name} and my age is ${age}`
console.log(aboutMe)