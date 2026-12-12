/* SEN0414 exam generator: question templates, version 1.0.0.
   Each template draws new names, data and values from a seeded random source and returns a question of one of the final's answer types
   (mcq, blank, cloze, match, order) with its answer and reasoning computed here. The bank builder runs many instances of every template
   in real Python and refuses the set if any answer differs, a gap or ordering item has a second working filling, or an instance comes close
   to a guarded exam. Templates are written for the course's practice pool and never from the final's or the resit's questions.
   Works in a browser (window.EXAMGEN) and in node (module.exports). */
(function (root) {
"use strict";
function RNG(seed) {
  var s = seed >>> 0;
  function next() { s = (s + 0x6D2B79F5) >>> 0; var t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }
  var R = {
    next: next,
    int: function (a, b) { return a + Math.floor(next() * (b - a + 1)); },
    pick: function (a) { return a[Math.floor(next() * a.length)]; },
    shuffle: function (a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(next() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; },
    sample: function (a, k) { return R.shuffle(a).slice(0, k); }
  };
  return R;
}
// Python's repr for the values these programs print
function pr(v) {
  if (typeof v === "string") return "'" + v + "'";
  if (typeof v === "boolean") return v ? "True" : "False";
  if (Array.isArray(v)) return "[" + v.map(pr).join(", ") + "]";
  return String(v);
}
function lit(a) { return "[" + a.map(function (x) { return typeof x === "string" ? "'" + x + "'" : String(x); }).join(", ") + "]"; }
function uniq(a) { var s = {}, o = []; a.forEach(function (x) { if (!s[x]) { s[x] = 1; o.push(x); } }); return o; }

var NAMES = ["Ada", "Alan", "Grace", "Linus", "Guido", "Barbara", "Ken", "Dennis", "Margaret", "Edsger", "Frances", "Donald"];
var WORDS = ["apple", "river", "cloud", "stone", "paper", "tiger", "lemon", "piano", "rocket", "garden", "bridge", "candle", "orange", "planet"];
var DIRS = ["reports", "backup", "photos", "notes", "music", "data", "archive", "docs", "letters", "drafts"];
var SHORT = ["big", "bit", "bone", "box", "bag", "bus", "cat", "cup", "cap", "car", "dog", "desk", "dot", "den", "map", "milk", "mat", "mug",
  "pen", "pot", "pin", "pod", "sun", "sky", "sea", "sap", "tea", "top", "toy", "tip"];

var BOOK = function (n) { return ["Automate the Boring Stuff with Python, 3rd edition, chapter " + n, "https://automatetheboringstuff.com/3e/chapter" + n + ".html"]; };
var BOOK_THREADS = ["Automate the Boring Stuff with Python, 2nd edition, chapter 17 (multithreading)", "https://automatetheboringstuff.com/2e/chapter17/"];
var D = {
  re: ["Python documentation: re, regular expression operations", "https://docs.python.org/3/library/re.html"],
  open: ["Python documentation: reading and writing files", "https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files"],
  pathlib: ["Python documentation: pathlib, object-oriented file system paths", "https://docs.python.org/3/library/pathlib.html"],
  json: ["Python documentation: json, JSON encoder and decoder", "https://docs.python.org/3/library/json.html"],
  os: ["Python documentation: os, files and directories", "https://docs.python.org/3/library/os.html#files-and-directories"],
  shutil: ["Python documentation: shutil, high-level file operations", "https://docs.python.org/3/library/shutil.html"],
  zipfile: ["Python documentation: zipfile, work with ZIP archives", "https://docs.python.org/3/library/zipfile.html"],
  threading: ["Python documentation: threading, thread-based parallelism", "https://docs.python.org/3/library/threading.html"],
  futures: ["Python documentation: concurrent.futures, launching parallel tasks", "https://docs.python.org/3/library/concurrent.futures.html"]
};

var T = [];
function add(t) { T.push(t); }

/* ---------------- choice parts: what a program prints ---------------- */
add({ id: "re_phone", type: "mcq", ch: [9], title: "Groups of a phone pattern", kw: ["group", "phone"], docs: [D.re, BOOK(9)],
  gen: function (R) {
    var a = R.int(200, 989), b = R.int(1000, 9999), a2 = R.int(200, 989), b2 = R.int(1000, 9999), g = R.pick([1, 2]);
    var x = g === 1 ? a : b, x2 = g === 1 ? a2 : b2, y = g === 1 ? b : a;
    return { stem: "The program looks for a phone number in a sentence; what does it print?",
      code: "import re\nphone = re.compile(r'(\\d{3})-(\\d{4})')\nmo = phone.search('Call " + a + "-" + b + " or " + a2 + "-" + b2 + "')\nprint(mo.group(" + g + "), mo.group())",
      out: x + " " + a + "-" + b, distract: [x2 + " " + a2 + "-" + b2, x + " " + x, y + " " + a + "-" + b, x + " " + a + "-" + b + " " + a2 + "-" + b2],
      why: "search() stops at the first match, " + a + "-" + b + "; group(" + g + ") is the text of group " + g + ", " + x + ", and group() is the whole match." };
  } });
add({ id: "re_anchor", type: "mcq", ch: [9], title: "Anchors at the start and end", kw: ["^", "$", "start", "end"], docs: [D.re, BOOK(9)],
  gen: function (R) {
    var K = R.pick([{ p: "^\\d+$", t: /^\d+$/, w: "is made of digits only" }, { p: "^[a-z]+$", t: /^[a-z]+$/, w: "is made of small letters only" },
      { p: "\\d$", t: /\d$/, w: "ends with a digit" }, { p: "^\\d", t: /^\d/, w: "starts with a digit" }]);
    var forms = [function () { return String(R.int(10, 999)); }, function () { return R.pick(SHORT); }, function () { return R.pick(SHORT) + R.int(1, 9); },
      function () { return R.int(1, 9) + R.pick(SHORT); }, function () { return R.int(1, 9) + " " + R.int(1, 9); }, function () { return R.pick(SHORT).toUpperCase(); }];
    var toks, hits;
    for (;;) { toks = uniq([0, 1, 2, 3].map(function () { return R.pick(forms)(); })); if (toks.length < 4) continue; hits = toks.filter(function (s) { return K.t.test(s); }); if (hits.length >= 1 && hits.length <= 3) break; }
    var miss = toks.filter(function (s) { return !K.t.test(s); });
    return { stem: "The program prints each text in which the pattern finds a match; what does it print?",
      code: "import re\nfor text in " + lit(toks) + ":\n    if re.search(r'" + K.p + "', text):\n        print(text, end=' ')",
      out: hits.join(" "), distract: [toks.join(" "), miss.join(" "), hits.concat(miss.slice(0, 1)).join(" "), hits.slice(1).join(" ") || miss[0], toks[0]],
      why: "The pattern r'" + K.p + "' matches a text that " + K.w + ": " + hits.join(", ") + "." };
  } });
add({ id: "re_alt", type: "mcq", ch: [9], title: "Choices with the pipe in a group", kw: ["pipe", "|", "Batman"], docs: [D.re, BOOK(9)],
  gen: function (R) {
    var F = R.pick([["Bat", ["man", "mobile", "copter", "cave"]], ["Super", ["man", "girl", "nova", "star"]], ["Sun", ["day", "rise", "set", "flower"]], ["Rain", ["bow", "coat", "drop", "fall"]]]);
    var alts = R.sample(F[1], 3), used = R.pick(alts), g = R.pick([0, 1]);
    var other = alts.filter(function (x) { return x !== used; })[0];
    var out = g === 1 ? used : F[0] + used;
    return { stem: "The program finds which word of a family a sentence names; what does it print?",
      code: "import re\nword = re.compile(r'" + F[0] + "(" + alts.join("|") + ")')\nmo = word.search('We saw the " + F[0] + used + " today')\nprint(mo.group(" + (g ? "1" : "") + "))",
      out: out, distract: [g === 1 ? F[0] + used : used, F[0], other, F[0] + other, alts.join("|")],
      why: "The pipe inside the group allows one of " + alts.join(", ") + "; group(1) is the ending that matched, " + used + ", and group() is the whole match, " + F[0] + used + "." };
  } });
add({ id: "re_optional", type: "mcq", ch: [9], title: "An optional letter with ?", kw: ["?", "optional", "zero or one"], docs: [D.re, BOOK(9)],
  gen: function (R) {
    var P = R.pick([["colo", "u", "r"], ["favo", "u", "rite"], ["behavio", "u", "r"], ["flavo", "u", "r"], ["humo", "u", "r"]]);
    var withU = P[0] + P[1] + P[2], noU = P[0] + P[2], wrong = P[0].slice(0, -1) + P[2];
    var words = R.shuffle([withU, noU, wrong].concat(R.sample([withU, noU], R.int(0, 2))));
    var found = words.filter(function (w) { return w === withU || w === noU; });
    return { stem: "The program counts how a word is spelled in a short text; what does it print?",
      code: "import re\nfound = re.findall(r'" + P[0] + P[1] + "?" + P[2] + "', '" + words.join(" ") + "')\nprint(len(found), found[-1])",
      out: found.length + " " + found[found.length - 1], distract: [words.length + " " + words[words.length - 1], (found.length - 1) + " " + found[found.length - 1], found.length + " " + found[0], (found.length + 1) + " " + wrong, found.length + " " + wrong, (found.length + 1) + " " + found[found.length - 1], found.length + " " + (found[found.length - 1] === withU ? noU : withU)],
      why: P[1] + "? makes the " + P[1] + " optional, so " + withU + " and " + noU + " match; " + wrong + " lacks a letter before the ending and does not." };
  } });
add({ id: "re_repeat", type: "mcq", ch: [9], title: "An exact number of repeats with {n}", kw: ["{", "repetition", "repeat"], docs: [D.re, BOOK(9)],
  gen: function (R) {
    var u = R.pick(["Ha", "Ho", "La", "Na", "Bo"]), n = R.int(2, 3), m = n + R.int(1, 2);
    function rep(k) { var s = ""; for (var i = 0; i < k; i++) s += u; return s; }
    return { stem: "The program measures how much of a repeated word a pattern takes; what does it print?",
      code: "import re\nmo = re.search(r'(" + u + "){" + n + "}', '" + rep(m) + "')\nprint(mo.group())",
      out: rep(n), distract: [rep(m), u, rep(n + 1) === rep(m) ? rep(n + 2) : rep(n + 1), rep(n - 1) || u + u + u + u],
      why: "{" + n + "} asks for exactly " + n + " repeats of the group, so the match is the first " + n + " of the " + m + "." };
  } });
add({ id: "re_wordstart", type: "mcq", ch: [9, 6], title: "Words that start with a letter", kw: ["\\b", "boundary", "findall"], docs: [D.re, BOOK(9)],
  gen: function (R) {
    var L = R.pick(["b", "c", "d", "m", "p", "s", "t"]), yes = SHORT.filter(function (w) { return w[0] === L; }), no = SHORT.filter(function (w) { return w[0] !== L; });
    var k = R.int(2, 3), words = R.shuffle(R.sample(yes, k).concat(R.sample(no, 5 - k)));
    var hits = words.filter(function (w) { return w[0] === L; });
    return { stem: "The program collects the words that start with one letter; what does it print?",
      code: "import re\nwords = re.findall(r'\\b" + L + "\\w+', '" + words.join(" ") + "')\nprint(len(words), words[-1])",
      out: hits.length + " " + hits[hits.length - 1], distract: [hits.length + " " + hits[0], (hits.length + 1) + " " + hits[hits.length - 1], "5 " + words[4], (hits.length - 1) + " " + hits[hits.length - 1]],
      why: "\\b marks a word boundary, so each match is a whole word starting with " + L + ": " + hits.join(", ") + "." };
  } });
add({ id: "re_digitruns", type: "mcq", ch: [9, 7], title: "Counting runs of digits into a dictionary", kw: ["findall", "\\d"], docs: [D.re, BOOK(9)],
  gen: function (R) {
    function tok() { var s = "", parts = R.int(0, 3); for (var i = 0; i < parts; i++) s += R.pick("abcdxyz") + R.int(1, 99); if (!s) s = R.pick(SHORT); return s; }
    var toks = []; while (toks.length < 4) { var t = tok(); if (toks.indexOf(t) < 0) toks.push(t); }
    function cnt(s) { var m = s.match(/\d+/g); return m ? m.length : 0; }
    var A = R.pick(toks), B = R.pick(toks.filter(function (x) { return x !== A; }));
    var digits = function (s) { return (s.match(/\d/g) || []).length; };
    return { stem: "The program counts the numbers inside each word and keeps the counts in a dictionary; what does it print?",
      code: "import re\ncounts = {}\nfor word in " + lit(toks) + ":\n    counts[word] = len(re.findall(r'\\d+', word))\nprint(counts['" + A + "'], counts['" + B + "'])",
      out: cnt(A) + " " + cnt(B), distract: [digits(A) + " " + digits(B), cnt(B) + " " + cnt(A), (cnt(A) + 1) + " " + cnt(B), cnt(A) + " " + (cnt(B) + 1), "4 4"],
      why: "\\d+ takes each run of digits as one match, so " + A + " holds " + cnt(A) + " and " + B + " holds " + cnt(B) + "." };
  } });

add({ id: "fi_count", type: "mcq", ch: [10, 8], title: "Lines and characters of a file", kw: ["read()", "splitlines", "newline"], docs: [D.open, BOOK(10)],
  gen: function (R) {
    var k = R.int(2, 4), lines = R.sample(WORDS, k), name = R.pick(WORDS) + ".txt", text = lines.join("\n") + "\n", n = text.length;
    var files = {}; files[name] = text;
    return { stem: "The program counts the lines and the characters of a small file; what does it print?",
      code: "# " + name + " holds " + k + " lines, each ending with a newline: " + lines.join(", ") + "\ntext = open('" + name + "').read()\nprint(len(text.splitlines()), len(text))",
      files: files, out: k + " " + n, distract: [k + " " + (n - k), k + " " + (n - 1), n + " " + k, (k + 1) + " " + n],
      why: "read() returns one string that still holds the " + k + " newline characters; " + (n - k) + " letters plus " + k + " newlines make " + n + "." };
  } });
add({ id: "fi_overwrite", type: "mcq", ch: [10, 6], title: "Writing a file twice in mode w", kw: ["'w'", "write mode", "overwrite"], docs: [D.open, BOOK(10)],
  gen: function (R) {
    var w = R.sample(WORDS, 4), A = w.slice(0, 2), B = w.slice(2, 2 + R.int(1, 2)), name = R.pick(["log", "notes", "list"]) + ".txt";
    var c1 = A.map(function (x) { return "    f.write('" + x + "\\n')"; }).join("\n"), c2 = B.map(function (x) { return "    f.write('" + x + "\\n')"; }).join("\n");
    return { stem: "The program writes a file in mode w twice; what does it print?",
      code: "with open('" + name + "', 'w') as f:\n" + c1 + "\nwith open('" + name + "', 'w') as f:\n" + c2 + "\nprint(open('" + name + "').read().splitlines())",
      out: pr(B), distract: [pr(A.concat(B)), pr(A), pr(B.concat(A)), pr([A[0]].concat(B))],
      why: "Opening in mode w empties the file first, so the second block replaces the lines the first one wrote." };
  } });
add({ id: "fi_path", type: "mcq", ch: [10], title: "Taking a path apart", kw: ["Path", "suffix", "parent"], docs: [D.pathlib, BOOK(10)],
  gen: function (R) {
    var ds = R.sample(DIRS, 2), stem = R.pick(WORDS), ext = R.pick([".txt", ".csv", ".md", ".log"]), file = stem + ext;
    var V = { "name": file, "suffix": ext, "parent.name": ds[1], "stem": stem };
    var attrs = R.sample(["name", "suffix", "parent.name", "stem"], 3);
    var wrong = { "name": stem, "suffix": ext.slice(1), "parent.name": ds[0], "stem": file };
    var out = attrs.map(function (a) { return V[a]; }).join(" ");
    var dist = attrs.map(function (a, i) { return attrs.map(function (b, j) { return i === j ? wrong[b] : V[b]; }).join(" "); });
    return { stem: "The program builds a path from three parts and takes it apart; what does it print?",
      code: "from pathlib import Path\np = Path('" + ds[0] + "') / '" + ds[1] + "' / '" + file + "'\nprint(" + attrs.map(function (a) { return "p." + a; }).join(", ") + ")",
      out: out, distract: dist.concat([attrs.map(function (a) { return wrong[a]; }).join(" ")]),
      why: "name is the last part (" + file + "), stem is the name without its suffix (" + stem + "), suffix keeps the dot (" + ext + "), and parent is the path without its last part, whose name is " + ds[1] + "." };
  } });
add({ id: "fi_exists", type: "mcq", ch: [10], title: "A file before and after writing it", kw: ["exists", "write_text"], docs: [D.pathlib, BOOK(10)],
  gen: function (R) {
    var name = R.pick(["todo", "plan", "memo", "list"]) + ".txt", text = R.pick(["buy", "call", "read", "send"]) + " " + R.pick(WORDS), n = text.length;
    return { stem: "The program checks for a file before and after writing it; what does it print?",
      code: "from pathlib import Path\n# the folder is empty\np = Path('" + name + "')\nprint(p.exists(), end=' ')\np.write_text('" + text + "')\nprint(p.exists(), len(p.read_text()))",
      out: "False True " + n, distract: ["True True " + n, "False True 2", "False False 0", "False True " + (n - 1)],
      why: "The file does not exist until write_text() creates it; its text, '" + text + "', has " + n + " characters, the space included." };
  } });
add({ id: "fi_json", type: "mcq", ch: [10, 7], title: "A dictionary to text and back", kw: ["json", "dumps", "loads"], docs: [D.json, BOOK(10)],
  gen: function (R) {
    var name = R.pick(NAMES), langs = R.sample(["Python", "C", "Java", "Go", "Rust", "SQL"], R.int(2, 3)), i = R.int(0, langs.length - 1);
    var other = langs.filter(function (x, j) { return j !== i; })[0];
    return { stem: "The program turns a dictionary into text and back; what does it print?",
      code: "import json\ndata = {'name': '" + name + "', 'langs': " + lit(langs) + "}\ntext = json.dumps(data)\nback = json.loads(text)\nprint(text[0], back['langs'][" + i + "])",
      out: "{ " + langs[i], distract: ["n " + langs[i], "{ " + other, "\" " + langs[i], "[ " + langs[i]],
      why: "dumps() returns plain text, so text[0] is its first character, the brace; loads() rebuilds the dictionary, whose list keeps its order." };
  } });
add({ id: "fi_nonempty", type: "mcq", ch: [10, 3], title: "Counting lines that are not empty", kw: ["readlines", "newline", "lines"], docs: [D.open, BOOK(10)],
  gen: function (R) {
    var w = R.sample(WORDS, R.int(3, 4)), e = R.int(1, 2), lines = w.slice();
    for (var i = 0; i < e; i++) lines.splice(R.int(1, lines.length - 1), 0, "");
    var name = R.pick(["poem", "notes", "song"]) + ".txt", files = {}; files[name] = lines.join("\n") + "\n";
    var desc = lines.map(function (x) { return x === "" ? "an empty line" : x; }).join(", ");
    return { stem: "The program counts the lines of a file that are not empty; what does it print?",
      code: "# " + name + " holds " + lines.length + " lines: " + desc + "\ncount = 0\nfor line in open('" + name + "'):\n    if line.strip() != '':\n        count = count + 1\nprint(count)",
      files: files, out: String(w.length), distract: [String(lines.length), String(e), String(w.length - 1), "0"],
      why: "Each line still ends with a newline; strip() removes it, so only the " + e + " empty line" + (e > 1 ? "s become" : " becomes") + " ''." };
  } });

add({ id: "or_walk", type: "mcq", ch: [11, 6], title: "Counting subfolders in a walk", kw: ["os.walk", "walk"], docs: [D.os, BOOK(11)],
  gen: function (R) {
    var subs = R.sample(["a", "b", "c", "d"], R.int(1, 3)), files = { "top/x.txt": "x" }, desc = ["top holds x.txt"], total = subs.length, dirs = [];
    desc[0] += " and the folder" + (subs.length > 1 ? "s " : " ") + subs.join(" and ");
    subs.forEach(function (s) { var k = R.int(0, 2), inner = ["e", "f"].slice(0, k).map(function (q) { return s + q; }); total += k;
      if (k === 0 && R.int(0, 1)) { files["top/" + s + "/" + s + ".txt"] = s; desc.push(s + " holds " + s + ".txt"); }
      else if (k === 0) { dirs.push("top/" + s); }
      inner.forEach(function (q) { dirs.push("top/" + s + "/" + q); });
      if (k) desc.push(s + " holds the folder" + (k > 1 ? "s " : " ") + inner.join(" and ")); });
    return { stem: "The program walks a small folder tree and counts its subfolders; what does it print?",
      code: "import os\n# " + desc.join("; ") + "\ncount = 0\nfor folder, subfolders, files in os.walk('top'):\n    count = count + len(subfolders)\nprint(count)",
      files: files, dirs: dirs, out: String(total), distract: [String(subs.length), String(total + 1), String(total - 1 > 0 ? total - 1 : total + 2), String(Object.keys(files).length), String(total + 2), String(total + 3)],
      why: "os.walk visits top and every folder below it; adding the subfolders each one holds counts every folder under top once: " + total + "." };
  } });
add({ id: "or_rename", type: "mcq", ch: [11, 6], title: "Renaming a file with move", kw: ["shutil.move", "rename"], docs: [D.shutil, BOOK(11)],
  gen: function (R) {
    var ext = R.pick([".txt", ".csv", ".md"]), ws = R.sample(["b", "c", "d", "e", "f", "g"], 3), names = ws.slice(0, 2).map(function (x) { return x + ext; });
    var oldn = R.pick(names), newn = R.pick(["a", "h", "z"]) + ext, files = {};
    names.forEach(function (n) { files[n] = n; });
    var after = names.filter(function (n) { return n !== oldn; }).concat([newn]).sort();
    return { stem: "The program renames a file inside its folder and lists the folder; what does it print?",
      code: "import shutil, os\n# the folder holds " + names.join(" and ") + "\nshutil.move('" + oldn + "', '" + newn + "')\nprint(sorted(os.listdir('.')))",
      files: files, out: pr(after), distract: [pr(names.slice().sort()), pr(names.concat([newn]).sort()), pr(after.slice().reverse()), pr([newn])],
      why: "Moving a file to a new name in the same folder renames it: " + oldn + " becomes " + newn + "; sorted() puts the names in order." };
  } });
add({ id: "or_zip", type: "mcq", ch: [11], title: "Packing files of one kind into an archive", kw: ["zipfile", "ZipFile", "namelist"], docs: [D.zipfile, BOOK(11)],
  gen: function (R) {
    var ext = R.pick([".txt", ".csv", ".md"]), others = [".py", ".log", ".png"], files = {}, keep = [], all = [];
    R.sample(["a", "b", "c", "d", "e"], 4).forEach(function (s, i) { var n = s + (i < 2 || R.int(0, 1) ? ext : R.pick(others)); files[n] = s; all.push(n); if (n.slice(-ext.length) === ext) keep.push(n); });
    keep.sort(); all.sort();
    return { stem: "The program packs only the files of one kind into an archive and lists it; what does it print?",
      code: "import zipfile, os\n# the folder holds " + all.join(", ") + "\nz = zipfile.ZipFile('pack.zip', 'w')\nfor name in sorted(os.listdir('.')):\n    if name.endswith('" + ext + "'):\n        z.write(name)\nz.close()\nprint(zipfile.ZipFile('pack.zip').namelist())",
      files: files, out: pr(keep), distract: [pr(all), pr(["pack.zip"]), "[]", pr(keep.slice(0, 1))],
      why: "Mode w creates the archive, endswith() keeps only the " + ext + " files, and each write() adds one of them in sorted order." };
  } });
add({ id: "or_dryrun", type: "mcq", ch: [11, 3], title: "A dry run before deleting", kw: ["dry run", "delete", "unlink"], docs: [D.os, BOOK(11)],
  gen: function (R) {
    var ext = R.pick([".txt", ".log", ".tmp"]), files = {}, all = [];
    R.sample(["a", "b", "c", "d"], R.int(3, 4)).forEach(function (s, i) { var n = s + (i < 2 ? ext : R.pick([".py", ".csv"])); files[n] = s; all.push(n); });
    all.sort(); var hit = all.filter(function (n) { return n.slice(-ext.length) === ext; });
    return { stem: "The program does a dry run of deleting files of one kind, then counts the files; what does it print?",
      code: "import os\n# the folder holds " + all.join(", ") + "\nfor name in sorted(os.listdir('.')):\n    if name.endswith('" + ext + "'):\n        print(name, end=' ')\nprint(len(os.listdir('.')))",
      files: files, out: hit.join(" ") + " " + all.length, distract: [hit.join(" ") + " " + (all.length - hit.length), all.join(" ") + " " + all.length, hit.join(" ") + " 0", hit.slice(0, 1).join(" ") + " " + all.length],
      why: "A dry run only prints the names it would delete; nothing is removed, so all " + all.length + " files remain." };
  } });

add({ id: "th_greet", type: "mcq", ch: [25, 4], title: "A thread, join and the order of output", kw: ["join", "start", "Thread"], docs: [D.threading, BOOK_THREADS],
  gen: function (R) {
    var name = R.pick(NAMES), hi = R.pick(["hi", "hello", "welcome"]), end = R.pick(["done", "bye", "finished"]);
    return { stem: "The program greets someone from a thread and then reports; what does it print?", threads: true,
      code: "import threading\ndef greet(name):\n    print('" + hi + "', name)\nt = threading.Thread(target=greet, args=['" + name + "'])\nt.start()\nt.join()\nprint('" + end + "')",
      out: hi + " " + name + "\n" + end, distract: [end + "\n" + hi + " " + name, end, hi + " " + name, hi + " " + name + "\n" + hi + " " + name],
      why: "join() waits for the thread, so its line is printed before the main program prints " + end + "." };
  } });
add({ id: "th_squares", type: "mcq", ch: [25, 7], title: "Threads filling one dictionary", kw: ["Thread", "args"], docs: [D.threading, BOOK_THREADS],
  gen: function (R) {
    var nums = R.sample([2, 3, 4, 5, 6, 7, 8, 9], 3), k = R.pick(nums);
    return { stem: "Three threads each store a square in one dictionary; what does it print?", threads: true,
      code: "import threading\nsquares = {}\ndef square(n):\n    squares[n] = n * n\nworkers = []\nfor n in " + lit(nums) + ":\n    w = threading.Thread(target=square, args=[n])\n    workers.append(w)\n    w.start()\nfor w in workers:\n    w.join()\nprint(len(squares), squares[" + k + "])",
      out: "3 " + (k * k), distract: ["1 " + (k * k), "3 " + (k * 2), "2 " + (k * k), "3 " + k],
      why: "Each thread adds its own key; after every join all three entries are there, and " + k + " squared is " + (k * k) + "." };
  } });
add({ id: "th_lock", type: "mcq", ch: [25, 3], title: "Adding under a lock", kw: ["Lock", "with lock"], docs: [D.threading, BOOK_THREADS],
  gen: function (R) {
    var w = R.int(2, 5), n = R.pick([100, 250, 500, 1000]);
    return { stem: w + " threads each add one " + n + " times to a shared total under a lock; what does it print?", threads: true,
      code: "import threading\nlock = threading.Lock()\ntotal = 0\ndef add():\n    global total\n    for i in range(" + n + "):\n        with lock:\n            total = total + 1\nworkers = []\nfor k in range(" + w + "):\n    w = threading.Thread(target=add)\n    workers.append(w)\n    w.start()\nfor w in workers:\n    w.join()\nprint(total)",
      out: String(w * n), distract: [String(n), "less than " + (w * n) + ", different each run", "0", String(w + n)],
      why: "The lock lets one thread at a time read and write total, so no addition is lost: " + w + " x " + n + " = " + (w * n) + "." };
  } });
add({ id: "th_pool", type: "mcq", ch: [25, 6], title: "Results of a pool in submission order", kw: ["ThreadPoolExecutor", "submit", "result"], docs: [D.futures, BOOK_THREADS],
  gen: function (R) {
    var op = R.pick([["double", "n * 2", function (x) { return x * 2; }], ["square", "n * n", function (x) { return x * x; }], ["plus_ten", "n + 10", function (x) { return x + 10; }]]);
    var nums = R.sample([1, 2, 3, 4, 5, 6, 7], 3), res = nums.map(op[2]), w = R.int(2, 4);
    var srt = res.slice().sort(function (a, b) { return a - b; });
    return { stem: "A pool runs a function on three numbers and the program prints the results; what does it print?", threads: true,
      code: "from concurrent.futures import ThreadPoolExecutor\ndef " + op[0] + "(n):\n    return " + op[1] + "\nwith ThreadPoolExecutor(max_workers=" + w + ") as pool:\n    futures = []\n    for n in " + lit(nums) + ":\n        futures.append(pool.submit(" + op[0] + ", n))\nfor f in futures:\n    print(f.result(), end=' ')",
      out: res.join(" "), distract: [srt.join(" ") === res.join(" ") ? srt.slice().reverse().join(" ") : srt.join(" "), nums.join(" "), res.slice().reverse().join(" "), res.slice(0, 2).join(" ")],
      why: "Each Future belongs to one submitted job; reading them in the list's order gives the results in submission order." };
  } });
add({ id: "th_twice", type: "mcq", ch: [25, 4], title: "Starting a thread a second time", kw: ["start", "RuntimeError"], docs: [D.threading, BOOK_THREADS],
  gen: function (R) {
    var w = R.pick(WORDS), msg = R.pick(["only once", "not again", "already started"]);
    return { stem: "The program tries to start the same thread a second time; what does it print?", threads: true,
      code: "import threading\nt = threading.Thread(target=print, args=['" + w + "'])\nt.start()\nt.join()\ntry:\n    t.start()\nexcept RuntimeError:\n    print('" + msg + "')",
      out: w + "\n" + msg, distract: [w + "\n" + w, msg, w, msg + "\n" + w],
      why: "A thread can be started only once; the second start() raises RuntimeError, which the except block catches." };
  } });

/* ---------------- gap parts: fill a program from a bank ---------------- */
add({ id: "g_filter", type: "blank", ch: [9, 6], title: "Keeping the codes that fit a pattern", kw: ["search", "compile"], docs: [D.re, BOOK(9)],
  gen: function (R) {
    var n = R.int(2, 3), keep = R.pick(["good", "kept", "valid"]), loop = R.pick(["word", "item"]), rx = R.pick(["code", "pattern"]);
    var re = new RegExp("^[A-Z]\\d{" + n + ",}$"), words = [];
    while (words.length < 4) { var w = R.pick("ABCD") + (R.int(0, 3) ? String(R.int(1, 9999)) : ""); if (words.indexOf(w) < 0) words.push(w); }
    var good = words.filter(function (w) { return re.test(w); });
    if (!good.length || good.length === 4) return null;
    return { stem: "The program keeps the codes made of one capital letter and at least " + n + " digits; fill the four gaps.",
      code: "import re\n" + rx + " = re.compile(r'^[A-Z]\\d{" + n + ",}$')\n" + keep + " = []\nfor " + loop + " in " + lit(words) + ":\n    if " + rx + ".[[1]](" + loop + "):\n        " + keep + ".[[2]]([[3]])\nprint([[4]])",
      bank: ["search", "append", loop, keep, rx], answer: [0, 1, 2, 3], expect: pr(good),
      why: "search() finds a match or returns None; matching codes are appended to " + keep + ", which is printed: " + pr(good) + "." };
  } });
add({ id: "g_count", type: "blank", ch: [9, 8], title: "Counting matches with findall", kw: ["findall"], docs: [D.re, BOOK(9)],
  gen: function (R) {
    var K = R.pick([{ p: "[aeiou]", t: /[aeiou]/g, w: "small vowels", items: R.sample(NAMES, 3) }, { p: "\\d", t: /\d/g, w: "digits", items: R.sample(["r2d2", "c3po", "b52", "k9", "pi314"], 3) }]);
    var tot = R.pick(["total", "count"]), lines = [], sum = 0;
    K.items.forEach(function (x) { var c = (x.match(K.t) || []).length; sum += c; lines.push(x + " " + c); });
    if (lines.length < 3) return null;
    return { stem: "The program counts the " + K.w + " in three words and their total; fill the four gaps.",
      code: "import re\nfind = re.compile(r'" + K.p + "')\n" + tot + " = 0\nfor name in " + lit(K.items) + ":\n    found = find.[[1]](name)\n    " + tot + " = " + tot + " + [[2]](found)\n    print(name, [[3]])\nprint([[4]])",
      bank: ["findall", "len", "len(found)", tot, "search"], answer: [0, 1, 2, 3], expect: lines.concat([String(sum)]).join("\n"),
      why: "findall() returns a list of every match; its length is that word's count, added to the running " + tot + ", " + sum + "." };
  } });
add({ id: "g_pathtext", type: "blank", ch: [10, 8], title: "Writing and reading text with a Path", kw: ["write_text", "read_text", "splitlines"], docs: [D.pathlib, BOOK(10)],
  gen: function (R) {
    var ls = R.sample(WORDS, R.int(2, 3)), i = R.pick([0, -1]), name = R.pick(WORDS) + ".txt";
    return { stem: "The program writes " + ls.length + " lines to a file and reads them back; fill the four gaps.",
      code: "from pathlib import Path\np = Path('" + name + "')\np.[[1]]('" + ls.join("\\n") + "\\n')\ntext = p.[[2]]()\nlines = text.[[3]]()\nprint(len(lines), [[4]][" + i + "])",
      bank: ["write_text", "read_text", "splitlines", "lines", "text"], answer: [0, 1, 2, 3], expect: ls.length + " " + (i === 0 ? ls[0] : ls[ls.length - 1]),
      why: "write_text() creates the file, read_text() returns it as one string, and splitlines() cuts it into a list of lines." };
  } });
add({ id: "g_writelines", type: "blank", ch: [10, 6], title: "Saving names one per line", kw: ["'w'", "readlines", "write"], docs: [D.open, BOOK(10)],
  gen: function (R) {
    var names = R.sample(NAMES, R.int(2, 4)), file = R.pick(["names", "team", "guests"]) + ".txt", v = R.pick(["count", "n"]);
    return { stem: "The program saves " + names.length + " names, one per line, and counts the lines it reads back; fill the four gaps.",
      code: "names = " + lit(names) + "\nwith open('" + file + "', [[1]]) as f:\n    for name in names:\n        f.write(name + [[2]])\nwith open('" + file + "') as f:\n    " + v + " = len(f.[[3]]())\nprint([[4]])",
      bank: ["'w'", "'\\n'", "readlines", v, "'r'"], answer: [0, 1, 2, 3], expect: String(names.length),
      why: "Mode w creates the file, each name ends with a newline, and readlines() returns one entry per line." };
  } });
add({ id: "g_rename", type: "blank", ch: [11, 8], title: "Renaming files that start with a word", kw: ["listdir", "startswith", "move"], docs: [D.shutil, D.os, BOOK(11)],
  gen: function (R) {
    var P = R.pick([["report", "final"], ["draft", "paper"], ["img", "photo"], ["old", "new"]]), k = R.int(2, 3), files = {}, names = [];
    for (var i = 1; i <= k; i++) { names.push(P[0] + i + ".txt"); }
    var extra = R.int(0, 1) ? "notes.txt" : null; if (extra) names.push(extra);
    names.forEach(function (n) { files[n] = n; });
    var after = names.map(function (n) { return n.indexOf(P[0]) === 0 ? n.replace(P[0], P[1]) : n; }).sort();
    return { stem: "The program renames every file that starts with " + P[0] + "; fill the four gaps.",
      code: "import shutil, os\n# the folder holds " + names.join(", ") + "\nfor name in sorted(os.[[1]]('.')):\n    if name.[[2]]('" + P[0] + "'):\n        new = name.replace('" + P[0] + "', '" + P[1] + "')\n        shutil.[[3]](name, new)\nprint(sorted(os.listdir([[4]])))",
      files: files, bank: ["listdir", "startswith", "move", "'.'", "copy"], answer: [0, 1, 2, 3], expect: pr(after),
      why: "listdir() gives the names, startswith() picks the ones to rename, and move() with a new name renames the file." };
  } });
add({ id: "g_zip", type: "blank", ch: [11, 8], title: "Packing files of one kind", kw: ["ZipFile", "endswith", "close"], docs: [D.zipfile, BOOK(11)],
  gen: function (R) {
    var ext = R.pick([".txt", ".csv", ".md"]), files = {}, all = [], keep = [];
    R.sample(["a", "b", "c", "d"], 3).forEach(function (s, i) { var n = s + (i < 2 ? ext : R.pick([".py", ".png"])); files[n] = s; all.push(n); if (i < 2) keep.push(n); });
    all.sort(); keep.sort();
    return { stem: "The program packs only the " + ext + " files of a folder into an archive; fill the four gaps.",
      code: "import zipfile, os\n# the folder holds " + all.join(", ") + "\nz = zipfile.ZipFile('pack.zip', [[1]])\nfor name in sorted(os.listdir('.')):\n    if name.[[2]]('" + ext + "'):\n        z.[[3]](name)\nz.[[4]]()\nprint(zipfile.ZipFile('pack.zip').namelist())",
      files: files, bank: ["'w'", "endswith", "write", "close", "'r'"], answer: [0, 1, 2, 3], expect: pr(keep),
      why: "Mode w creates the archive, endswith() keeps the " + ext + " files, write() adds each one and close() finishes the archive." };
  } });
add({ id: "g_threadcount", type: "blank", ch: [25, 7], title: "Threads counting words into a dictionary", kw: ["Thread", "start", "join"], docs: [D.threading, BOOK_THREADS],
  gen: function (R) {
    var t1 = R.sample(WORDS, R.int(1, 3)).join(" "), t2 = R.sample(WORDS, R.int(2, 4)).join(" ");
    var s = t1.split(" ").length + t2.split(" ").length;
    return { stem: "Two threads count the words of two texts into one dictionary; fill the four gaps.", threads: true,
      code: "import threading\ncounts = {}\ndef count_words(name, text):\n    counts[name] = len(text.split())\ntexts = {'a': '" + t1 + "', 'b': '" + t2 + "'}\nworkers = []\nfor name in texts:\n    w = threading.[[1]](target=count_words, args=[name, texts[name]])\n    workers.append(w)\n    w.[[2]]()\nfor w in [[3]]:\n    w.[[4]]()\nprint(counts['a'] + counts['b'])",
      bank: ["Thread", "start", "workers", "join", "Lock"], answer: [0, 1, 2, 3], expect: String(s),
      why: "Each Thread is started once and joined before the dictionary is read: " + t1.split(" ").length + " words plus " + t2.split(" ").length + " words." };
  } });
add({ id: "g_deposit", type: "blank", ch: [25, 4], title: "Safe deposits under a lock", kw: ["Lock", "with", "join"], docs: [D.threading, BOOK_THREADS],
  gen: function (R) {
    var n = R.pick([200, 300, 500]), w = R.int(2, 4), v = R.pick(["balance", "stock"]);
    return { stem: w + " threads make deposits into one " + v + " safely; fill the four gaps.", threads: true,
      code: "import threading\nlock = threading.[[1]]()\n" + v + " = 0\ndef deposit():\n    global " + v + "\n    for i in range(" + n + "):\n        [[2]] lock:\n            " + v + " = " + v + " + 1\nworkers = []\nfor k in range(" + w + "):\n    w = threading.Thread(target=[[3]])\n    workers.append(w)\n    w.start()\nfor w in workers:\n    w.[[4]]()\nprint(" + v + ")",
      bank: ["Lock", "with", "deposit", "join", "start"], answer: [0, 1, 2, 3], expect: String(n * w),
      why: "A with block holds the lock around each update, and joining every thread waits for all " + (n * w) + " deposits." };
  } });

/* ---------------- sentence gaps ---------------- */
// A frame may carry pt, the course point it tests: a paper never holds two items with the same point, so one item cannot cue another.
function pickFrame(R, frames, avoid) { var ok = frames.filter(function (f) { return !f.pt || !avoid[f.pt]; }); var f = R.pick(ok.length ? ok : frames); var v = typeof f.v === "function" ? f.v(R) : JSON.parse(JSON.stringify(f.v)); v.pt = f.pt ? [f.pt] : []; return v; }
function cloze(id, ch, title, kw, docs, frames) {
  add({ id: id, type: "cloze", ch: ch, title: title, kw: kw, docs: docs, gen: function (R, avoid) { return pickFrame(R, frames, avoid || {}); } });
}
cloze("c_regex", [9], "Explaining pattern behaviour", ["group", "None", "\\d"], [D.re, BOOK(9)], [
  { pt: "quantifier", v: { stem: "A pattern meant to find phone numbers finds nothing; complete the explanation.", text: "A program looking for numbers like 555-0199 uses r'\\d-\\d' and finds nothing in 'Call 555-0199', because \\d matches only [[1]] digit; adding [[2]] after each \\d lets it match one or more digits, and wrapping the first part in [[3]] makes it a group.", bank: ["one", "+", "parentheses", "every", "brackets"], answer: [0, 1, 2], why: "\\d stands for exactly one digit, so the pattern needs one digit, a dash and one digit side by side; + repeats it one or more times, and parentheses make a group." } },
  { pt: "nonecheck", v: { stem: "A program crashes on a text with no match; complete the explanation.", text: "The program calls mo.group() and crashes on a text with no match, because search() then returns [[1]] instead of a [[2]] object; testing the result with [[3]] before reading the group prevents the crash.", bank: ["None", "Match", "if", "list", "for"], answer: [0, 1, 2], why: "With no match search() gives None, which has no group(); an if test on the result guards the call." } },
  { pt: "repeat", v: function (R) { var u = R.pick(["Ha", "La", "Na"]), n = R.int(2, 3); return { stem: "Complete the explanation of a repeat count.", text: "The pattern r'(" + u + "){" + n + "}' needs the group [[1]] times in a row, so it does not match a text holding " + u + " only [[2]] time" + (n - 1 > 1 ? "s" : "") + ", and in a longer run it takes the [[3]] repeats.", bank: [String(n), String(n - 1), "first " + n, String(n + 2), "last"], answer: [0, 1, 2], why: "{" + n + "} counts exactly " + n + " repeats; search() returns the leftmost match, the first " + n + "." }; } }]);
cloze("c_files", [10], "Explaining file behaviour", ["readlines", "newline", "json"], [D.open, D.json, BOOK(10)], [
  { pt: "newlines", v: { stem: "A program prints a blank line under every line of a file; complete the explanation.", text: "The program reads a file with readlines() and prints each line, and a blank line appears under every line, because each line still ends with [[1]] and print() adds [[2]]; calling [[3]]() on each line removes the extra one.", bank: ["its own newline", "a second newline", "strip", "a space", "upper"], answer: [0, 1, 2], why: "readlines() keeps each line's newline and print() adds its own, so two line breaks follow each line; strip() removes the first." } },
  { pt: "json", v: { stem: "A program cannot read a saved dictionary back; complete the explanation.", text: "A program saves a dictionary with json.dumps() and later reads the file into back with read(); the file holds only plain text, json.[[1]]() turns that text back into a [[2]], and without that step back['name'] fails because back is a [[3]].", bank: ["loads", "dictionary", "string", "dumps", "list"], answer: [0, 1, 2], why: "read() returns the saved text as a string; json.loads() rebuilds the dictionary from it." } },
  { pt: "pathparts", v: function (R) { var d = R.pick(DIRS), f = R.pick(WORDS); return { stem: "A program prints the wrong extension; complete the explanation.", text: "A program builds p = Path('" + d + "') / '" + f + ".txt' and prints p.suffix expecting txt, but it prints [[1]], because suffix keeps the [[2]]; printing p.suffix[[[3]]:] gives txt.", bank: [".txt", "dot", "1", f, "0"], answer: [0, 1, 2], why: "suffix is '.txt' with its dot; slicing from index 1 drops the dot." }; } }]);
cloze("c_organize", [11], "Explaining file organizing", ["os.walk", "dry run", "unlink"], [D.os, D.shutil, BOOK(11)], [
  { pt: "walk", v: { stem: "A walk prints folder names where file names were wanted; complete the explanation.", text: "A program meant to print every file of a tree prints folder names instead, because in for folder, subfolders, files in os.walk(top) it loops over [[1]] instead of [[2]]; the [[3]] value of each step holds the file names.", bank: ["subfolders", "files", "third", "first", "a copy of"], answer: [0, 1, 2], why: "Each step of os.walk() gives the folder path, then the subfolder names, then the file names: the third value." } },
  { pt: "dryrun", v: { stem: "Complete the sentence about deleting files safely.", text: "Before deleting files, a program should run once with the delete call replaced by [[1]], because os.unlink() deletes a file [[2]] and does not use the [[3]].", bank: ["print", "permanently", "recycle bin", "copy", "slowly"], answer: [0, 1, 2], why: "A dry run prints what would be deleted; os.unlink() removes the file for good, with no recycle bin." } },
  { pt: "rename", v: function (R) { var o = R.pick(["draft", "img", "report"]), nw = R.pick(["final", "photo", "paper"]); return { stem: "Complete the explanation of renaming a file.", text: "shutil.move('" + o + ".txt', '" + nw + ".txt') leaves [[1]] file in the folder: the file keeps its [[2]] and only its [[3]] changes.", bank: ["one", "contents", "name", "two", "old name"], answer: [0, 1, 2], why: "A move to a new name in the same folder is a rename: one file, same contents, new name." }; } }]);
cloze("c_threads", [25], "Explaining thread behaviour", ["join", "ThreadPoolExecutor", "Thread"], [D.threading, D.futures, BOOK_THREADS], [
  { pt: "pool", v: function (R) { var w = R.int(3, 5), j = w + R.int(2, 4); return { stem: "A pool with " + w + " workers receives " + j + " jobs; complete the explanation.", text: "A pool made with max_workers=" + w + " receives " + j + " jobs: at most [[1]] jobs run at the same time, the others [[2]] for a free worker, and each submit() returns a [[3]] whose result() gives that job's value.", bank: [String(w), "wait", "Future", String(j), "Thread"], answer: [0, 1, 2], why: "The pool keeps " + w + " worker threads; queued jobs wait for one, and submit() hands back a Future for each job." }; } },
  { pt: "startonce", v: { stem: "A program starts the same thread object twice to repeat its work; complete the explanation.", text: "Calling start() a second time on the same thread raises an error, because a thread can be started only [[1]]; to repeat the work the program must create a new [[2]] with the same [[3]].", bank: ["once", "Thread", "target", "twice", "lock"], answer: [0, 1, 2], why: "A finished thread cannot be restarted; a new Thread object with the same target function runs the work again." } },
  { pt: "daemon", v: { stem: "Complete the sentence about a daemon thread.", text: "A thread made with daemon=True does not keep the program [[1]]: when the main program [[2]], such a thread is stopped, so its remaining work is [[3]].", bank: ["running", "ends", "lost", "busy", "saved"], answer: [0, 1, 2], why: "The program exits when only daemon threads are left, and they stop with it." } }]);

/* ---------------- matching: five of a chapter's pairs ---------------- */
function match(id, ch, title, kw, docs, stem, pairs, why) {
  add({ id: id, type: "match", ch: ch, title: title, kw: kw, docs: docs, gen: function (R, avoid) {
    avoid = avoid || {}; var ok = pairs.filter(function (x) { return !x[2] || !avoid[x[2]]; }); if (ok.length < 5) ok = pairs;
    var p = R.sample(ok, 5), resp = R.shuffle(p.map(function (x) { return x[1]; }));
    return { stem: stem, premises: p.map(function (x) { return x[0]; }), responses: resp, answer: p.map(function (x) { return "ABCDE"[resp.indexOf(x[1])]; }), why: why,
      pt: p.filter(function (x) { return x[2]; }).map(function (x) { return x[2]; }) };
  } });
}
match("m_regex", [9], "Tasks and the patterns that do them", ["pattern"], [D.re, BOOK(9)], "Match each task to the pattern that does it.", [
  ["Find a three-digit area code", "r'\\d{3}'"], ["Check that the whole text is digits", "r'^\\d+$'"], ["Find any small vowel", "r'[aeiou]'"],
  ["Accept both color and colour", "r'colou?r'"], ["Find Batman or Batmobile", "r'Bat(man|mobile)'"], ["Find each word that starts with b", "r'\\bb\\w+'"],
  ["Find exactly two Ha in a row", "r'(Ha){2}'", "repeat"]], "Each pattern does one task only: {3} counts digits, ^ and $ cover the whole text, [ ] is one of a set, ? makes a letter optional, | chooses an ending, \\b marks a word start, {2} repeats a group.");
match("m_files", [10], "File problems and their fixes", ["Path", "write"], [D.pathlib, D.open, BOOK(10)], "Match each problem a program has with files and paths to its fix.", [
  ["The program needs only a file's extension, such as .csv", "Read the extension with p.suffix", "pathparts"], ["A report goes into a folder that does not exist yet", "Create the folder first with Path('reports').mkdir()"],
  ["Two log entries run together on one line", "End each written entry with '\\n'"], ["Reading a settings file fails on a computer where it does not exist", "Check Path('settings.json').exists() first"],
  ["A path built as 'data' + name lacks the separator", "Join the parts with Path('data') / name"], ["A dictionary must be stored in a text file", "Turn it into text with json.dumps()", "json"]],
  "suffix gives the extension, mkdir() makes a folder, write() adds no newline, exists() checks first, the / operator adds the separator, and json.dumps() turns data into text.");
match("m_organize", [11], "Organizing problems and their fixes", ["send2trash", "rmdir", "extractall"], [D.os, D.shutil, D.zipfile, BOOK(11)], "Match each problem a program has when organizing files to its fix.", [
  ["A dry run printed the right names, but the real run left every file in place", "Replace print() with the delete call", "dryrun"], ["os.unlink() fails because the path is an empty folder", "Delete an empty folder with os.rmdir()"],
  ["A deleted file cannot be found in the recycle bin", "Use send2trash() instead of os.unlink()"], ["Unzipped files land in the current folder instead of their own", "Pass the target folder to extractall()", "zip"],
  ["A filter written as '.txt' in name also catches report.txt.bak", "Test the name with endswith('.txt')"], ["A whole folder with its subfolders must be copied", "Use shutil.copytree()"]],
  "A dry run deletes nothing until print() is replaced; unlink() is for files; send2trash uses the recycle bin; extractall() takes a target; endswith() checks the end only; copytree() copies a whole tree.");
match("m_threads", [25], "Thread problems and their fixes", ["daemon", "args", "target"], [D.threading, D.futures, BOOK_THREADS], "Match each problem a threaded program has to its fix.", [
  ["Two threads share one dictionary and each overwrites the other's entry", "Give each thread its own key"], ["The program never exits while a background thread loops forever", "Make the looping thread a daemon", "daemon"],
  ["The thread's function is called without its argument", "Pass the argument in args=[...]"], ["target=work() runs the work in the main thread before the thread starts", "Pass target=work without parentheses"],
  ["Ten thousand threads for ten thousand small jobs slow the program down", "Use a ThreadPoolExecutor with a few workers", "pool"], ["The program should stop waiting for a thread after 2 seconds", "Call join(timeout=2)"]],
  "Separate keys keep entries apart; a daemon does not keep the program alive; args carries arguments; work() would call the function at once; a pool reuses a few threads; join(timeout) limits the wait.");

/* ---------------- ordering ---------------- */
function order(id, ch, title, kw, docs, procs) {
  add({ id: id, type: "order", ch: ch, title: title, kw: kw, docs: docs, gen: function (R, avoid) { return pickFrame(R, procs, avoid || {}); } });
}
order("o_regex", [9], "Steps of using a pattern", ["compile", "sub", "findall"], [D.re, BOOK(9)], [
  { pt: "sub", v: { stem: "Put the steps of a program that replaces every phone number in a text with *** in order.", steps: ["Import the re module", "Compile the phone pattern into a Regex object", "Call sub() with '***' and the text", "Keep the text that sub() returns", "Print the kept text"], why: "The module is needed to compile, the compiled pattern to call sub(), and sub() returns a new text, which must be kept before it is printed." } },
  { v: function (R) { var t = R.pick(["a1 b22 c333", "x5 y66 z777", "p9 q88 r1234"]), nums = t.match(/\d+/g), last = nums[nums.length - 1];
    return { stem: "Put the five lines in the order that makes the program print " + last + " " + nums.length + ".", code_order: true, expect: last + " " + nums.length,
      steps: ["import re", "pattern = re.compile(r'\\d+')", "found = pattern.findall('" + t + "')", "last = found[-1]", "print(last, len(found))"], why: "Each line uses a name the line before it creates, so only one order runs." }; } }]);
order("o_files", [10], "Steps of saving and reading data", ["json", "write_text", "read_text"], [D.json, D.pathlib, BOOK(10)], [
  { pt: "json", v: { stem: "Put the steps of saving settings and loading them back in order.", steps: ["Build the settings dictionary", "Turn it into text with json.dumps()", "Write the text to settings.json", "Read the text back from settings.json", "Turn the text into a dictionary with json.loads()"], why: "The data must exist before it becomes text, be written before it is read, and be read before it becomes a dictionary again." } },
  { v: function (R) { var ls = R.sample(WORDS, R.int(2, 4)), name = R.pick(WORDS) + ".txt";
    return { stem: "Put the five lines in the order that makes the program print " + ls.length + ".", code_order: true, expect: String(ls.length),
      steps: ["from pathlib import Path", "p = Path('" + name + "')", "p.write_text('" + ls.join("\\n") + "')", "lines = p.read_text().splitlines()", "print(len(lines))"], why: "The path is needed before writing, and the file must be written before it can be read and split." }; } }]);
order("o_organize", [11], "Steps of organizing files safely", ["dry run", "move"], [D.os, D.shutil, BOOK(11)], [
  { pt: "dryrun", v: { stem: "Put the steps of deleting old log files safely in order.", steps: ["Write the loop that finds the old log files", "Put print() where the delete call will go", "Run the program and check the printed names", "Replace print() with os.unlink()", "Run the program again to delete the files"], why: "A dry run with print() shows what would go before anything is deleted for good." } },
  { pt: "rename", v: { stem: "Put the steps of renaming every report file in order.", steps: ["List the names in the folder with os.listdir()", "Keep the names that start with report", "Build each new name with replace()", "Rename each file with shutil.move()", "List the folder again to check the new names"], why: "The names must be known and filtered before new names are built, and the files renamed before the result can be checked." } }]);
order("o_threads", [25], "Steps of using threads", ["Thread", "join", "submit"], [D.threading, D.futures, BOOK_THREADS], [
  { v: { stem: "Put the steps of counting words in several files with threads in order.", steps: ["Write the function that counts the words of one file", "Create one Thread per file with that function as target", "Start every thread", "Join every thread", "Add up the counts and print the total"], why: "The target must exist before the threads, threads run only after start(), and the counts are complete only after every join()." } },
  { pt: "pool", v: { stem: "Put the steps of adding up the results of jobs run on a pool in order.", steps: ["Create a ThreadPoolExecutor with a few workers", "Submit every job and keep its Future", "Read each Future's result()", "Add each result to a running total", "Print the total"], why: "Jobs can be submitted only to an existing pool, results exist only after submitting, and the total is complete only after every result is added." } }]);

/* ---------------- citations: the slides of the chapter's lecture deck and the sections of its page that teach each template's point ---------------- */
var CITE = {
  re_phone: { s: [14, 40], p: ["GroupingParentheses", "MatchObjectAccess"] }, re_anchor: { s: [26], p: ["StartEndAnchors"] }, re_alt: { s: [15], p: ["Alternation"] },
  re_optional: { s: [23], p: ["OptionalQuantifier"] }, re_repeat: { s: [24], p: ["BraceQuantifier"] }, re_wordstart: { s: [27, 31], p: ["WordBoundary", "FindallMethod"] },
  re_digitruns: { s: [31, 19], p: ["FindallMethod", "ShorthandClasses"] }, g_filter: { s: [9, 24, 26], p: ["CompileAndSearch", "StartEndAnchors"] },
  g_count: { s: [31, 18], p: ["FindallMethod", "CharacterSets"] }, c_regex: { s: [19, 23, 24, 9], p: ["ShorthandClasses", "PlusQuantifier", "BraceQuantifier", "CompileAndSearch"] },
  m_regex: { s: [15, 18, 23, 24, 26, 27], p: ["Alternation", "CharacterSets", "OptionalQuantifier", "StartEndAnchors", "WordBoundary"] }, o_regex: { s: [9, 33, 31], p: ["CompileAndSearch", "SubMethod", "FindallMethod"] },
  fi_count: { s: [20, 21], p: ["ReadMethods", "OpenAndModes"] }, fi_overwrite: { s: [24, 22], p: ["OpenAndModes", "WriteMethod"] },
  fi_path: { s: [10, 6], p: ["PathAttributes", "PathJoining"] }, fi_exists: { s: [15, 18], p: ["PathValidity", "WriteAndReadText"] },
  fi_json: { s: [30], p: ["JsonSaving"] }, fi_nonempty: { s: [21], p: ["LineIteration", "ReadMethods"] }, g_pathtext: { s: [18], p: ["WriteAndReadText"] },
  g_writelines: { s: [22, 24], p: ["WriteMethod", "OpenAndModes"] }, c_files: { s: [21, 30, 10], p: ["ReadMethods", "JsonSaving", "PathAttributes"] },
  m_files: { s: [10, 13, 6, 15, 24, 30], p: ["PathAttributes", "MakingFolders", "PathJoining", "PathValidity", "JsonSaving"] }, o_files: { s: [30, 18], p: ["JsonSaving", "WriteAndReadText"] },
  or_walk: { s: [21], p: ["WalkTree"] }, or_rename: { s: [9], p: ["MoveAsRename"] }, or_zip: { s: [27], p: ["CreateZip", "NameList"] },
  or_dryrun: { s: [14], p: ["DryRun"] }, g_rename: { s: [9, 20], p: ["MoveAsRename", "ListDirectory"] }, g_zip: { s: [27], p: ["CreateZip"] },
  c_organize: { s: [21, 14, 9, 12, 15], p: ["WalkTree", "DryRun", "MoveAsRename", "PermanentDeletion"] }, m_organize: { s: [12, 15, 7, 14, 29], p: ["DeleteEmptyFolder", "RecycleBin", "CopyFolderTree", "DryRun", "ExtractAll"] },
  o_organize: { s: [14, 9, 20], p: ["DryRun", "MoveAsRename", "ListDirectory"] }, th_greet: { s: [14], p: ["JoinWaits", "StartAThread"] },
  th_squares: { s: [12, 6], p: ["ArgsAndKwargs", "StartAThread"] }, th_lock: { s: [28], p: ["LockFixesCounter"] },
  th_pool: { s: [43, 42], p: ["FutureStates", "PoolBasics"] }, th_twice: { s: [15], p: ["StartOnce"] },
  g_threadcount: { s: [12, 14], p: ["ArgsAndKwargs", "JoinWaits"] }, g_deposit: { s: [28], p: ["LockFixesCounter"] },
  c_threads: { s: [39, 43, 15, 17], p: ["PoolBasics", "StartOnce", "DaemonDiesWithProgram"] }, m_threads: { s: [17, 12, 39], p: ["DaemonThreads", "WrongCallRunsNow", "ArgsAndKwargs", "PoolBasics", "JoinTimeout"] },
  o_threads: { s: [14, 43, 39], p: ["JoinWaits", "FutureStates", "PoolBasics"] }
};
T.forEach(function (t) { t.cite = CITE[t.id]; });
var PT = { fi_path: "pathparts", th_twice: "startonce", fi_json: "json", or_dryrun: "dryrun", or_rename: "rename", g_rename: "rename", or_walk: "walk", th_pool: "pool", th_lock: "lock", g_deposit: "lock", or_zip: "zip", g_zip: "zip", re_repeat: "repeat", re_optional: "quantifier", fi_count: "newlines" };
T.forEach(function (t) { t.pt = PT[t.id] || null; });
/* ---------------- generation ---------------- */
function make(t, seed, avoid) {
  var R = RNG(seed), it = null, guard = 0;
  while (!it && guard++ < 50) it = t.gen(R, avoid || {});
  if (!it) throw new Error("template " + t.id + " gave no item");
  it.pt = (it.pt || []).concat(t.pt ? [t.pt] : []);
  it.tid = t.id; it.type = t.type; it.ch = t.ch; it.title = t.title; it.kw = t.kw; it.docs = t.docs; it.seed = seed;
  if (t.type === "mcq") {
    var ds = uniq(it.distract.filter(function (d) { return d !== it.out && d !== ""; })).slice(0, 3);
    if (ds.length < 3) throw new Error("template " + t.id + " seed " + seed + ": too few distractors");
    var opts = R.shuffle([it.out].concat(ds));
    it.options = opts; it.answer = opts.indexOf(it.out);
  }
  return it;
}
var api = { templates: T, make: make, RNG: RNG, version: "1.0.0" };
if (typeof module !== "undefined" && module.exports) module.exports = api; else root.EXAMGEN = api;
})(this);
