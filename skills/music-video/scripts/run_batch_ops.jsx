/* Pure ES3 Headless Batch Runner for AE MCP Ops (Fresh Blank Project)
 * Note: runHeadlessJsx preloads AEMCP.handlers automatically; do NOT $.evalFile host scripts here.
 */
(function () {
  var ops = AEMCP_INPUT.ops || [];
  var results = [];
  function resolveRefs(val) {
    if (typeof val === "string" && val.indexOf("$ref:") === 0) {
      var idx = parseInt(val.substring(5), 10);
      return results[idx] && results[idx].id !== undefined ? results[idx].id : val;
    }
    if (val instanceof Array) {
      var arr = [];
      for (var i = 0; i < val.length; i++) arr.push(resolveRefs(val[i]));
      return arr;
    }
    if (val && typeof val === "object") {
      var obj = {};
      for (var k in val) {
        if (val.hasOwnProperty(k)) obj[k] = resolveRefs(val[k]);
      }
      return obj;
    }
    return val;
  }

  for (var i = 0; i < ops.length; i++) {
    var op = ops[i];
    var fn = AEMCP.handlers[op.command];
    if (!fn) throw new Error("Unknown AE MCP command at op " + i + ": " + op.command);
    var resolved = resolveRefs(op.args || {});
    var r = fn(resolved);
    results.push(r || {});
  }
  var scan = AEMCP.handlers["ae_expression_scan_errors"]({ scope: "project" });
  return { executed: ops.length, expressionScan: scan };
})();
