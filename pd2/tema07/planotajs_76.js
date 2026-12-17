
const LAPA = 'Uzdevumi';

function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('Plānotājs')
    .addItem('Atzīmēt nokavētos', 'atzimetNokavetos')
    .addItem('Saraksts pa cilvēkiem', 'sarakstsPaCilvekiem')
    .addToUi();
}

function atzimetNokavetos() {
  const lapa = SpreadsheetApp.getActiveSpreadsheet()
    .getSheetByName(LAPA);

  const dati = lapa.getDataRange().getValues();
  const sodien = new Date();
  sodien.setHours(0, 0, 0, 0);

  let nokaveti = 0;

  for (let i = 1; i < dati.length; i++) {
    if (dati[i][0] === '') continue;

    const termins = dati[i][2];
    const statuss = dati[i][3];
    const rinda = lapa.getRange(i + 1, 1, 1, 4);

    if (!(termins instanceof Date)) {
      rinda.setBackground('#fff2cc');
    } else if (termins < sodien && statuss !== 'Gatavs') {
      rinda.setBackground('#f4cccc');
      nokaveti++;
    } else {
      rinda.setBackground(null);
    }
  }

  SpreadsheetApp.getUi().alert(
    'Nokavēti uzdevumi: ' + nokaveti
  );
}

function sarakstsPaCilvekiem() {
  const tabula = SpreadsheetApp.getActiveSpreadsheet();
  const dati = tabula.getSheetByName(LAPA)
    .getDataRange().getValues();

  let pec = {};

  for (let i = 1; i < dati.length; i++) {
    const uzdevums = dati[i][0];
    const kurs = dati[i][1];

    if (uzdevums === '' || dati[i][3] === 'Gatavs') {
      continue;
    }

    if (pec[kurs] === undefined) {
      pec[kurs] = [];
    }

    pec[kurs].push(uzdevums);
  }

  let lapa = tabula.getSheetByName('Pa cilvēkiem');

  if (lapa === null) {
    lapa = tabula.insertSheet('Pa cilvēkiem');
  }

  lapa.clear();
  lapa.appendRow(['Atbildīgais', 'Uzdevumi']);

  for (let kurs in pec) {
    lapa.appendRow([kurs, pec[kurs].join(', ')]);
  }
}
