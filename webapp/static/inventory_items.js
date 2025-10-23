// Predefined items by section
const inventorySections = {
  "Produce (Fruits & Vegetables)": ["Apples", "Bananas", "Oranges", "Tomatoes", "Potatoes", "Onions", "Carrots", "Spinach", "Broccoli", "Grapes"],
  "Bakery": ["White Bread", "Whole Wheat Bread", "Croissants", "Bagels", "Muffins"],
  "Dairy": ["Milk", "Cheese", "Butter", "Yogurt", "Cream"],
  "Meat & Seafood": ["Chicken Breast", "Ground Beef", "Pork Chops", "Salmon", "Shrimp"],
  "Grains & Staples": ["Rice", "Pasta", "Flour", "Sugar", "Salt"],
  "Packaged / Dry Goods": ["Cereal", "Oats", "Chips", "Crackers", "Nuts"],
  "Personal Care & Hygiene": ["Toothpaste", "Soap", "Shampoo", "Toilet Paper", "Sanitary Pads"],
  "Household & Cleaning Supplies": ["Laundry Detergent", "Dish Soap", "Sponges", "Trash Bags", "Paper Towels"],
  "Beverages & Snacks": ["Juice", "Soda", "Coffee", "Tea", "Cookies"],
  "Frozen Foods": ["Frozen Pizza", "Ice Cream", "Frozen Vegetables", "Frozen Berries", "Frozen Meals"],
  "Baby Products": ["Diapers", "Baby Wipes", "Baby Formula", "Baby Food", "Baby Lotion"],
  "Pet Supplies": ["Dog Food", "Cat Food", "Pet Shampoo", "Pet Treats", "Cat Litter"],
  "Health & Wellness / Pharmacy": ["Pain Reliever", "Vitamins", "Bandages", "Cough Syrup", "Thermometer"],
  "Beauty & Cosmetics": ["Lipstick", "Foundation", "Mascara", "Face Wash", "Moisturizer"],
  "Miscellaneous / Seasonal Items": ["Batteries", "Umbrella", "Sunscreen", "Holiday Decor", "Gift Wrap"]
};

function renderSections() {
  const container = document.getElementById('inventory-sections');
  for (const [section, items] of Object.entries(inventorySections)) {
    const sectionDiv = document.createElement('div');
    sectionDiv.className = 'mb-4';
    sectionDiv.innerHTML = `<h5>${section}</h5>`;
    const row = document.createElement('div');
    row.className = 'row';
    items.forEach(item => {
      row.innerHTML += `<div class='col-md-4 mb-2'><label><input type='checkbox' name='item' value='${item}'> ${item}</label> <input type='number' name='stock' class='form-control d-inline-block w-50 ms-2' placeholder='Stock' min='0' style='width:100px;display:inline-block;'></div>`;
    });
    sectionDiv.appendChild(row);
    container.appendChild(sectionDiv);
  }
}

document.addEventListener('DOMContentLoaded', function() {
  renderSections();
  document.getElementById('add-custom-item').onclick = function() {
    const customList = document.getElementById('custom-items');
    const row = document.createElement('div');
    row.className = 'row mb-2';
    row.innerHTML = `<div class='col-md-6'><input type='text' name='item' class='form-control' placeholder='Custom item name' required></div><div class='col-md-4'><input type='number' name='stock' class='form-control' placeholder='Stock' min='0' required></div><div class='col-md-2 d-flex align-items-center'><button type='button' class='btn btn-danger btn-sm remove-row'>&times;</button></div>`;
    customList.appendChild(row);
  };
  document.getElementById('custom-items').addEventListener('click', function(e) {
    if (e.target.classList.contains('remove-row')) {
      e.target.closest('.row').remove();
    }
  });
});
