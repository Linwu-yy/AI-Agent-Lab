// ==============================================
// 林昱臻 个人网站 - 脚本
// ==============================================

// ---------- 导航高亮 ----------
const sections = document.querySelectorAll('section[id]');
const navLinks = document.querySelectorAll('nav ul li a');

function updateActiveLink() {
    let currentId = '';
    const scrollPos = window.scrollY + 120;
    sections.forEach(section => {
        const top = section.offsetTop;
        const height = section.offsetHeight;
        if (scrollPos >= top && scrollPos < top + height) {
            currentId = section.getAttribute('id');
        }
    });
    navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === '#' + currentId) {
            link.classList.add('active');
        }
    });
}
window.addEventListener('scroll', updateActiveLink, { passive: true });
updateActiveLink();

// ---------- 图片灯箱（点击查看原图） ----------
const galleryImages = document.querySelectorAll('.gallery-item img');

if (galleryImages.length > 0) {
    // 动态创建灯箱 DOM
    const lightbox = document.createElement('div');
    lightbox.className = 'lightbox';
    lightbox.id = 'lightbox';
    lightbox.innerHTML = `
        <button class="lightbox-close" aria-label="关闭">✕</button>
        <button class="lightbox-prev" aria-label="上一张">‹</button>
        <button class="lightbox-next" aria-label="下一张">›</button>
        <img src="" alt="">
        <div class="lightbox-caption"></div>
    `;
    document.body.appendChild(lightbox);

    const lbImg = lightbox.querySelector('img');
    const lbCaption = lightbox.querySelector('.lightbox-caption');
    let currentIndex = 0;

    function showImage(index) {
        currentIndex = (index + galleryImages.length) % galleryImages.length;
        const img = galleryImages[currentIndex];
        // 优先展示原图（data-full），没有则用缩略图
        lbImg.src = img.dataset.full || img.src;
        lbImg.alt = img.alt;
        lbCaption.textContent = img.alt;
    }

    function openLightbox(index) {
        showImage(index);
        lightbox.classList.add('active');
        document.body.style.overflow = 'hidden';
    }

    function closeLightbox() {
        lightbox.classList.remove('active');
        document.body.style.overflow = '';
    }

    // 点击图片打开灯箱
    galleryImages.forEach((img, i) => {
        img.addEventListener('click', () => openLightbox(i));
    });

    // 关闭按钮
    lightbox.querySelector('.lightbox-close').addEventListener('click', closeLightbox);

    // 上一张 / 下一张
    lightbox.querySelector('.lightbox-prev').addEventListener('click', (e) => {
        e.stopPropagation();
        showImage(currentIndex - 1);
    });
    lightbox.querySelector('.lightbox-next').addEventListener('click', (e) => {
        e.stopPropagation();
        showImage(currentIndex + 1);
    });

    // 点击背景关闭
    lightbox.addEventListener('click', (e) => {
        if (e.target === lightbox) closeLightbox();
    });

    // 键盘操作：ESC 关闭，← → 切换
    document.addEventListener('keydown', (e) => {
        if (!lightbox.classList.contains('active')) return;
        if (e.key === 'Escape') closeLightbox();
        if (e.key === 'ArrowLeft') showImage(currentIndex - 1);
        if (e.key === 'ArrowRight') showImage(currentIndex + 1);
    });
}

// ---------- 微信二维码弹窗 ----------
const wechatBtn = document.getElementById('wechatBtn');
const qrModal = document.getElementById('qrModal');
const closeModal = document.getElementById('closeModal');

if (wechatBtn && qrModal && closeModal) {
    wechatBtn.addEventListener('click', function(e) {
        e.preventDefault();
        qrModal.classList.add('active');
    });

    closeModal.addEventListener('click', function() {
        qrModal.classList.remove('active');
    });

    qrModal.addEventListener('click', function(e) {
        if (e.target === qrModal) {
            qrModal.classList.remove('active');
        }
    });
}
