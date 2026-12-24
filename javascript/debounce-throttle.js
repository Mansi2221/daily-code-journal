function debounce(fn, delay) {
  let timeoutId;
  return function (...args) {
    clearTimeout(timeoutId);
    timeoutId = setTimeout(() => fn.apply(this, args), delay);
  };
}

function throttle(fn, interval) {
  let lastTime = 0;
  return function (...args) {
    const now = Date.now();
    if (now - lastTime >= interval) {
      lastTime = now;
      return fn.apply(this, args);
    }
  };
}

const debouncedLog = debounce((msg) => console.log(`Debounced: ${msg}`), 300);
const throttledLog = throttle((msg) => console.log(`Throttled: ${msg}`), 1000);

console.log("Debounce and throttle utilities ready");
