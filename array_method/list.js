let list = [];
viewList();

function addItem(items) {
  list.push(items);
  console.log(`${items} added to the grocery list.`);
}

addItem("Milk");
addItem("Bread");
addItem("Eggs");
viewList();

function removeItem(items) {
  const index = list.indexOf(items);
  if (index === -1) {
    console.log(`${items} is not in the grocery list.`);
  } else {
    list.splice(index, 1);
    console.log(`${items} removed from the grocery list.`);
  }
}

removeItem("Bread");

function viewList() {
  if (list.length === 0) {
    console.log("The grocery list is empty.");
  } else {
    console.log("Grocery List:");

    for (let i = 0; i < list.length; i++) {
      console.log(`${i + 1}. ${list[i]}`);
    }
  }
}

viewList();
removeItem("Cheese");
