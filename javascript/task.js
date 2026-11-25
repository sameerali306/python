function doubleOdds(numbers) {
    // Write code here
   return numbers.map(nums=>{
    if (nums%2 !==0) {
        return nums*2;
        
    }
    return nums

   })
}
let result = doubleOdds([0, 7, 8, 13, 20]);
console.log(result)