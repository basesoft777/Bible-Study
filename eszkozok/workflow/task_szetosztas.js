export const meta = {
  name: 'task-szetosztas',
  description: 'Egy jóváhagyott terv-task szétosztása: részek párhuzamosan, opcionális számláló-ellenőr, egy Opus-kör; jelentések fájlba, egy összesítő sor',
  whenToUse: 'Csak a terv `vegrehajtas` = workflow* sorú, a szerkesztő által jóváhagyott taskjára (F241 D54, KU14.1); a workflow_jovahagyas_or.py hook kapuzza.',
  phases: [
    { title: 'Részek', detail: 'a task részei párhuzamosan (kodolo-sonnet, ill. olvasó alágens)' },
    { title: 'Számláló', detail: 'szamlalo-ellenor, ha a gazda kéri' },
    { title: 'Opus-kör', detail: 'egy független ellenőr (opus) a részek együttes eredményén' },
  ],
}

// F241 D54, KU14.1 (a szerkesztő, 2026-12-22: „Igen, így legyen, írd be a KU14.1-be”).
// Bemenet (args, a gazda adja; a hook a korlátokat a task-táblához méri):
//   szal, task          a task kulcsa az adat/terv_taskok.tsv-ben
//   mod                 'workflow' (kódoló részek) vagy 'workflow-olvaso' (csak olvasó részek)
//   korlat              {lepes, alagens, perc, keret}: a sor korlátai; a lépés és az alágens itt kemény,
//                       a perc a gazdáé (háttér-időzítő, TaskStop), a keret a futás utáni mérés alapja
//   brief               a `terv_futtat.py brief <szál> <task> --json` kimenete (objektum)
//   reszek              [{id, feladat, irhato: [út…], modell?}]: a gazda bontása; az írható utak nem fedhetik egymást
//   szamlalo            opcionális: a szamlalo-ellenor feladata (szöveg; a kimeneti TSV útját is ő adja)
//   mappa               a jelentések mappája: abszolút út a repón kívül (a hook ellenőrzi), `/`-re vagy `\`-re végződik;
//                       minden alágens ide ír; a scratchpad, a side-session-notes vagy a rendszer ideiglenes mappája alatt
//                       (a fuggetlen-ellenor Write-jogát a KU12.7, #1382 csak oda engedi; a hook ellenőrzi)
//   alap                a git-alap, amelyhez az Opus-kör a munkafa változását méri
// Kimenet: egyetlen összesítő sor (szöveg). A teljes jelentések a mappában.

const HIBA = (uzenet) => { throw new Error('task-szetosztas: ' + uzenet) }
const MODOK = ['workflow', 'workflow-olvaso']
const PLAFON = { lepes: 4, alagens: 10, perc: 120, keret: 20 }   // a kemény plafon (SEMA 2.104, `vegrehajtas`)

function kozosUtak(a, b) {
  const ki = []
  for (const x of a) for (const y of b) {
    let k = null
    if (x === y) k = x
    else if (x.endsWith('/') && y.startsWith(x)) k = x
    else if (y.endsWith('/') && x.startsWith(y)) k = y
    if (k !== null && !ki.includes(k)) ki.push(k)
  }
  return ki
}

function ellenoriz(a) {
  if (!a || typeof a !== 'object') HIBA('az args hiányzik')
  for (const k of ['szal', 'task', 'mod', 'mappa', 'alap']) if (typeof a[k] !== 'string' || !a[k].trim()) HIBA('az args.' + k + ' hiányzik')
  if (!MODOK.includes(a.mod)) HIBA('ismeretlen mód: ' + a.mod + ' (' + MODOK.join(', ') + ')')
  if (!/[\\/]$/.test(a.mappa)) HIBA('az args.mappa `/`-re vagy `\\`-re végződjön')
  if (!/^([A-Za-z]:[\\/]|\/)/.test(a.mappa)) HIBA('az args.mappa abszolút út legyen (a repón kívül)')
  const k = a.korlat || {}
  for (const n of Object.keys(PLAFON)) {
    if (!Number.isInteger(k[n]) || k[n] < 1) HIBA('a korlat.' + n + ' pozitív egész kell')
    if (k[n] > PLAFON[n]) HIBA('a korlat.' + n + ' (' + k[n] + ') a plafon (' + PLAFON[n] + ') fölött')
  }
  if (!Array.isArray(a.reszek) || !a.reszek.length) HIBA('az args.reszek üres')
  const idk = new Set()
  for (const r of a.reszek) {
    if (!r || typeof r.id !== 'string' || !/^[A-Za-z0-9_.-]+$/.test(r.id)) HIBA('hibás rész-azonosító: ' + JSON.stringify(r && r.id))
    if (idk.has(r.id)) HIBA('a rész kétszer áll: ' + r.id)
    idk.add(r.id)
    if (typeof r.feladat !== 'string' || !r.feladat.trim()) HIBA('a(z) ' + r.id + ' rész feladata üres')
    if (!Array.isArray(r.irhato)) HIBA('a(z) ' + r.id + ' rész irhato-ja nem lista')
    if (a.mod === 'workflow-olvaso' && r.irhato.length) HIBA('olvasó módban a(z) ' + r.id + ' rész nem írhat követett fájlt')
    if (a.mod === 'workflow' && !r.irhato.length) HIBA('a(z) ' + r.id + ' kódoló rész írható út nélkül')
  }
  for (let i = 0; i < a.reszek.length; i++) for (let j = i + 1; j < a.reszek.length; j++) {
    const kozos = kozosUtak(a.reszek[i].irhato, a.reszek[j].irhato)
    if (kozos.length) HIBA('átfedő írható út: ' + a.reszek[i].id + ' és ' + a.reszek[j].id + ' (' + kozos.join(', ') + ')')
  }
  const lepes = 2 + (a.szamlalo ? 1 : 0)
  const alagens = a.reszek.length + (a.szamlalo ? 1 : 0) + 1
  if (lepes > k.lepes) HIBA('a futás ' + lepes + ' lépés, a korlát ' + k.lepes)
  if (alagens > k.alagens) HIBA('a futás ' + alagens + ' alágens, a korlát ' + k.alagens)
  return { lepes, alagens }
}

const terv = ellenoriz(args)
const cim = args.szal + ' ' + args.task
const briefSzoveg = JSON.stringify(args.brief || {}, null, 1)
log(cim + ': ' + args.reszek.length + ' rész, ' + terv.alagens + ' alágens / ' + args.korlat.alagens + ', ' + terv.lepes + ' lépés / ' + args.korlat.lepes)

const RESZ_SEMA = {
  type: 'object',
  properties: {
    allapot: { type: 'string', enum: ['kesz', 'hiba', 'kerdes'] },
    sor: { type: 'string', description: 'egy sor: a mért lelet számmal, legfeljebb 300 karakter' },
    fajl: { type: 'string', description: 'a teljes jelentés fájlja' },
  },
  required: ['allapot', 'sor', 'fajl'],
}
const ELLENOR_SEMA = {
  type: 'object',
  properties: {
    elso_sor: { type: 'string', description: 'a jelentés első sora: TISZTA vagy ELTÉRÉS: <n> tétel' },
    fajl: { type: 'string' },
  },
  required: ['elso_sor', 'fajl'],
}

function reszPrompt(r) {
  const fajl = args.mappa + r.id + '.md'
  const kozos = [
    'A ' + cim + ' task egy része (F241 D54, KU14.1, Workflow-szétosztás). Rész: ' + r.id + '.',
    'Feladat: ' + r.feladat,
    'A task briefje (a táblából, `terv_futtat.py brief --json`):', briefSzoveg,
    'A teljes jelentésed a(z) ' + fajl + ' fájlba írd (egyetlen írás); a válaszod a strukturált kimenet: állapot, egy sor számmal, a fájl útja.',
    'Ne commitolj, ne pusholj; a többi rész ugyanabban a munkafában dolgozik, más fájlokon.',
  ]
  if (args.mod === 'workflow') {
    kozos.splice(2, 0, 'Írható fájlok (csak ezek): ' + r.irhato.join(', ') + '. Más fájlhoz nem nyúlsz; ha kellene, `kerdes` állapottal megállsz.')
  } else {
    kozos.splice(2, 0, 'Csak olvasol: követett fájlt nem írsz, nem hozol létre, nem törölsz; egyetlen írásod a jelentésfájl.')
  }
  return kozos.join('\n')
}

phase('Részek')
function reszOpciok(r) {
  const o = { label: 'resz:' + r.id, phase: 'Részek', schema: RESZ_SEMA }
  if (args.mod === 'workflow') {
    o.agentType = 'kodolo-sonnet'   // a modellt a definíció adja (sonnet)
  } else {
    o.agentType = 'general-purpose'
    o.model = r.modell || 'sonnet'
  }
  return o
}
const reszek = await pipeline(args.reszek, (r) => agent(reszPrompt(r), reszOpciok(r)))
const reszSorok = args.reszek.map((r, i) => {
  const x = reszek[i]
  return x ? r.id + ': ' + x.allapot + ' — ' + x.sor : r.id + ': nincs eredmény (kihagyva vagy hiba)'
})
const kesz = reszek.filter((x) => x && x.allapot === 'kesz').length

let szamlalo = null
if (args.szamlalo) {
  phase('Számláló')
  szamlalo = await agent([
    'A ' + cim + ' task számlálójának független mérése (F241 D54, KU14.1).',
    args.szamlalo,
    'A kimeneti TSV-d (az egyetlen fájl, amelyet írsz, a repón kívül): ' + args.mappa + 'szamlalo.tsv; a válaszod a strukturált kimenet (a fájl útja ez a TSV).',
  ].join('\n'), { label: 'szamlalo', phase: 'Számláló', schema: RESZ_SEMA, agentType: 'szamlalo-ellenor' })
}

phase('Opus-kör')
const ellenor = await agent([
  'Független ellenőrzés a ' + cim + ' task Workflow-futásának eredményén (F241 D54, KU14.1; egy kör, újraellenőrzés nincs: D46 4.).',
  'Tartomány: a munkafa változása a(z) ' + args.alap + ' alaphoz képest (`git diff ' + args.alap + '` és `git status --porcelain`; a változás még nincs commitolva).',
  args.mod === 'workflow-olvaso'
    ? 'Olvasó mód: a munkafában követett fájl nem változhatott; ha változott, az ELTÉRÉS.'
    : 'Az írható utak összesen: ' + args.reszek.map((r) => r.irhato.join(', ')).join('; ') + '. Ezen kívüli változás ELTÉRÉS.',
  'A task briefje:', briefSzoveg,
  'A részek jelentései (a fájlokat magad olvasod):', reszSorok.join('\n'),
  szamlalo ? 'A számláló: ' + szamlalo.allapot + ' — ' + szamlalo.sor + ' (' + szamlalo.fajl + ')' : 'Számláló nem futott.',
  'A jelentésfájl: ' + args.mappa + 'ellenor.md. A válaszod a strukturált kimenet: az első sor és a fájl útja.',
].join('\n'), { label: 'opus-kor', phase: 'Opus-kör', schema: ELLENOR_SEMA, agentType: 'fuggetlen-ellenor', model: 'opus' })

return [
  'KU14.1-WF ' + cim + ' (' + args.mod + ')',
  'részek ' + kesz + '/' + args.reszek.length + ' kész',
  szamlalo ? 'számláló: ' + szamlalo.allapot : 'számláló: –',
  'Opus-kör: ' + (ellenor ? ellenor.elso_sor : 'nincs eredmény'),
  'alágens ' + terv.alagens + '/' + args.korlat.alagens + ', lépés ' + terv.lepes + '/' + args.korlat.lepes,
  'jelentések: ' + args.mappa,
].join(' · ')
