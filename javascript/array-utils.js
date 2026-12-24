function chunk(arr, size) {
  const chunks = [];
  for (let i = 0; i < arr.length; i += size) {
    chunks.push(arr.slice(i, i + size));
  }
  return chunks;
}

function flatten(arr, depth = Infinity) {
  return depth > 0
    ? arr.reduce(
        (acc, val) =>
          acc.concat(Array.isArray(val) ? flatten(val, depth - 1) : val),
        []
      )
    : arr.slice();
}

function groupBy(arr, keyFn) {
  return arr.reduce((groups, item) => {
    const key = typeof keyFn === "function" ? keyFn(item) : item[keyFn];
    (groups[key] = groups[key] || []).push(item);
    return groups;
  }, {});
}

function unique(arr) {
  return [...new Set(arr)];
}

function intersection(a, b) {
  const setB = new Set(b);
  return [...new Set(a)].filter((x) => setB.has(x));
}

console.log("chunk:", chunk([1, 2, 3, 4, 5], 2));
console.log("flatten:", flatten([1, [2, [3, [4]]]]));
console.log(
  "groupBy:",
  groupBy(["one", "two", "three"], (s) => s.length)
);
console.log("unique:", unique([1, 2, 2, 3, 3, 3]));
console.log("intersection:", intersection([1, 2, 3], [2, 3, 4]));
