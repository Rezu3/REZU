function addEduRow() {
  const list = document.getElementById('education-list');
  const div = document.createElement('div');
  div.className = 'row-group edu-row';
  div.innerHTML = `
    <input type="text" name="exam[]" placeholder="পরীক্ষা" />
    <input type="text" name="year[]" placeholder="সাল" />
    <input type="text" name="board[]" placeholder="Board / University" />
    <input type="text" name="percent[]" placeholder="%" />`;
  list.appendChild(div);
}

function addExpRow() {
  const list = document.getElementById('experience-list');
  const div = document.createElement('div');
  div.className = 'row-group exp-row';
  div.innerHTML = `
    <input type="text" name="exp_org[]" placeholder="প্রতিষ্ঠানের নাম" />
    <input type="text" name="exp_role[]" placeholder="পদ" />
    <input type="text" name="exp_year[]" placeholder="সময়কাল" />`;
  list.appendChild(div);
}

function addStrengthRow() {
  const list = document.getElementById('strength-list');
  const div = document.createElement('div');
  div.className = 'row-group';
  div.innerHTML = `<input type="text" name="strength[]" placeholder="নতুন দক্ষতা..." />`;
  list.appendChild(div);
}