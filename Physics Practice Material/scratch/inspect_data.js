const fs = require('fs');
const path = require('path');

const filePath = path.join(__dirname, '..', 'Physics Practice.html');
const content = fs.readFileSync(filePath, 'utf8');

// Find the <script>const DATA={...}
const match = content.match(/const DATA\s*=\s*({[\s\S]*?});/);
if (!match) {
  console.log('DATA not found in HTML');
  process.exit(1);
}

let DATA;
try {
  DATA = JSON.parse(match[1]);
} catch (e) {
  console.error('Error parsing JSON:', e.message);
  // Try to clean up/eval if JSON.parse fails (sometimes JS objects are not pure JSON)
  try {
    eval('DATA = ' + match[1]);
  } catch (e2) {
    console.error('Eval failed too:', e2.message);
    process.exit(1);
  }
}

console.log('Total Chapters:', DATA.chapters.length);
DATA.chapters.forEach(ch => {
  console.log(`Chapter ${ch.no}: ${ch.name} (id: ${ch.id})`);
  ch.sheets.forEach(sh => {
    const mcqs = sh.questions.filter(q => q.o).length;
    const nums = sh.questions.filter(q => !q.o).length;
    console.log(`  Sheet ${sh.n}: ${sh.title} - ${sh.questions.length} questions (${mcqs} MCQs, ${nums} Numericals)`);
  });
});
