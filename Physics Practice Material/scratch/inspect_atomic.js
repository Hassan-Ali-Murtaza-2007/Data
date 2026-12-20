const fs = require('fs');
const path = require('path');

const filePath = path.join(__dirname, '..', 'Physics Practice.html');
const content = fs.readFileSync(filePath, 'utf8');

const index = content.indexOf('atomic-physics');
if (index === -1) {
  console.log('atomic-physics not found');
} else {
  console.log(content.substring(index - 200, index + 800));
}
