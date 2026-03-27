/* Copy token to clipboard */
function copyToken() {
    var key = document.getElementById('token-key').textContent;
    var label = document.getElementById('copy-label');

    navigator.clipboard.writeText(key).then(function() {
        label.textContent = 'Copied!';
        setTimeout(function() {
            label.textContent = 'Copy';
        }, 2000);
    }).catch(function() {
        // Fallback for older browsers
        var range = document.createRange();
        range.selectNode(document.getElementById('token-key'));
        window.getSelection().removeAllRanges();
        window.getSelection().addRange(range);
        document.execCommand('copy');
        window.getSelection().removeAllRanges();
        label.textContent = 'Copied!';
        setTimeout(function() {
            label.textContent = 'Copy';
        }, 2000);
    });
}
