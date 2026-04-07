const fs = require('fs');
const path = require('path');

// Install canvas if not available: npm install canvas

// Simple image data generator - creates colored placeholders with text
const images = {
  '1-xc.jpg': { color: '#10b981', name: 'XC Racing' },
  '2-trail.jpg': { color: '#d97706', name: 'Trail' },
  '3-downcountry.jpg': { color: '#0ea5e9', name: 'Downcountry' },
  '4-enduro.jpg': { color: '#ef4444', name: 'Enduro' },
  '5-downhill.jpg': { color: '#8b5cf6', name: 'Downhill' },
  '6-xc-alt.jpg': { color: '#059669', name: 'XC Cross' },
  '7-trail-alt.jpg': { color: '#b45309', name: 'Trail Master' },
  '8-enduro-alt.jpg': { color: '#dc2626', name: 'Enduro Plus' },
};

// Create SVG-based images and convert to base64 PNG data
// For now, we'll create simple HTML5 canvas-based SVG images

const outputDir = path.join(__dirname, 'client', 'public', 'images');

// Create SVG placeholders
Object.entries(images).forEach(([filename, { color, name }]) => {
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="500" height="400">
    <defs>
      <linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" style="stop-color:${color};stop-opacity:0.8" />
        <stop offset="100%" style="stop-color:${color};stop-opacity:1" />
      </linearGradient>
    </defs>
    <rect width="500" height="400" fill="url(#grad)"/>
    <rect x="50" y="50" width="400" height="300" fill="none" stroke="white" stroke-width="3" rx="10"/>
    <text x="250" y="200" font-size="48" font-weight="bold" fill="white" text-anchor="middle" font-family="Arial">
      ${name}
    </text>
    <text x="250" y="250" font-size="24" fill="white" text-anchor="middle" font-family="Arial" opacity="0.8">
      Mountain Bike
    </text>
  </svg>`;

  const svgPath = path.join(outputDir, filename.replace('.jpg', '.svg'));
  fs.writeFileSync(svgPath, svg);
  console.log(`Created ${svgPath}`);
});

console.log('Image files created successfully!');
