// Classic Forum - 自定义JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // 自动隐藏alert消息
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // 确认删除操作
    const deleteForms = document.querySelectorAll('form[data-confirm]');
    deleteForms.forEach(function(form) {
        form.addEventListener('submit', function(e) {
            const message = form.dataset.confirm || '确定要执行此操作吗?';
            if (!confirm(message)) {
                e.preventDefault();
            }
        });
    });

    // 文本框自动聚焦
    const autoFocus = document.querySelector('[data-autofocus]');
    if (autoFocus) {
        autoFocus.focus();
    }

    // 字数统计
    const textareas = document.querySelectorAll('[data-maxlength]');
    textareas.forEach(function(textarea) {
        const maxLength = parseInt(textarea.dataset.maxlength);
        const counter = document.createElement('small');
        counter.className = 'text-muted float-end';
        textarea.parentNode.appendChild(counter);

        function updateCounter() {
            const remaining = maxLength - textarea.value.length;
            counter.textContent = remaining + ' / ' + maxLength;
            counter.className = remaining < 0 ? 'text-danger float-end' : 'text-muted float-end';
        }

        textarea.addEventListener('input', updateCounter);
        updateCounter();
    });
});

// AJAX点赞函数
function toggleLike(url, element) {
    fetch(url, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            // 更新按钮状态
            const icon = element.querySelector('i');
            if (data.liked) {
                icon.classList.remove('bi-heart');
                icon.classList.add('bi-heart-fill');
            } else {
                icon.classList.remove('bi-heart-fill');
                icon.classList.add('bi-heart');
            }
            // 更新计数
            const count = element.querySelector('.like-count');
            if (count) {
                count.textContent = data.count;
            }
        }
    })
    .catch(error => console.error('Error:', error));
}

// 显示回复表单
function showReplyForm(replyId) {
    const form = document.getElementById('reply-form-' + replyId);
    if (form) {
        form.style.display = 'block';
    }
}

// 隐藏回复表单
function hideReplyForm(replyId) {
    const form = document.getElementById('reply-form-' + replyId);
    if (form) {
        form.style.display = 'none';
    }
}
