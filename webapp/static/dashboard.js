document.addEventListener('DOMContentLoaded', function() {
  // Example Chart.js bar chart
  const ctx = document.getElementById('inventoryChart').getContext('2d');
  new Chart(ctx, {
    type: 'bar',
    data: {
      labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
      datasets: [{
        label: 'Inventory Trend',
        data: [120, 150, 170, 140, 180, 160],
        backgroundColor: '#4fd1c5',
      }]
    },
    options: {
      responsive: true,
      plugins: { legend: { display: false } }
    }
  });
});