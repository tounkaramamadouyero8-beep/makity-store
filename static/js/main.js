// ==================== Document Ready ==================== 
document.addEventListener('DOMContentLoaded', function() {
    initializeCart();
    initializeFilters();
});

// ==================== Cart Functions ====================
function initializeCart() {
    const cartBadge = document.querySelector('.navbar-nav .badge');
    if (cartBadge) {
        updateCartCount();
    }
}

function updateCartCount() {
    const cartItems = document.querySelectorAll('[data-cart-item]');
    const count = cartItems.length;
    const badge = document.querySelector('.navbar-nav .badge');
    
    if (badge) {
        if (count > 0) {
            badge.textContent = count;
            badge.style.display = 'inline-block';
        } else {
            badge.style.display = 'none';
        }
    }
}

function addToCart(productId) {
    const quantity = document.getElementById('quantity')?.value || 1;
    const form = event.target.closest('form');
    
    if (form) {
        // Submit the form normally
        return true;
    }
    
    return false;
}

function updateCartItem(itemId) {
    const quantityInput = document.querySelector(`input[name="quantity"][data-item-id="${itemId}"]`);
    if (quantityInput) {
        const quantity = quantityInput.value;
        if (quantity > 0) {
            // Form submission handled by Django
            return true;
        }
    }
    return false;
}

// ==================== Filter Functions ====================
function initializeFilters() {
    const sortSelect = document.querySelector('select[name="sort"]');
    if (sortSelect) {
        sortSelect.addEventListener('change', function() {
            this.form.submit();
        });
    }

    // Price range filter
    const minPriceInput = document.querySelector('input[name="min_price"]');
    const maxPriceInput = document.querySelector('input[name="max_price"]');
    
    if (minPriceInput || maxPriceInput) {
        document.querySelectorAll('input[name="min_price"], input[name="max_price"]').forEach(input => {
            input.addEventListener('change', function() {
                this.form.submit();
            });
        });
    }
}

// ==================== Search ====================
function performSearch(query) {
    if (query.length >= 2) {
        // Can be enhanced with AJAX for live search
        document.querySelector('form').submit();
    }
}

// ==================== Product Details ====================
function changeMainImage(src) {
    const mainImage = document.getElementById('mainImage');
    if (mainImage) {
        mainImage.src = src;
    }
}

function selectRating(rating) {
    document.getElementById(`rating${rating}`).checked = true;
}

// ==================== Wishlist ====================
function toggleWishlist(productId) {
    const btn = event.target;
    const url = btn.dataset.addUrl;
    
    fetch(url, {
        method: 'POST',
        headers: {
            'X-CSRFToken': getCookie('csrftoken'),
            'X-Requested-With': 'XMLHttpRequest'
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            btn.classList.toggle('active');
            showNotification('Article ajouté à la wishlist!', 'success');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('Erreur lors de la mise à jour', 'error');
    });
}

// ==================== Notifications ====================
function showNotification(message, type = 'info') {
    const alertClass = `alert-${type}`;
    const alertElement = document.createElement('div');
    alertElement.className = `alert ${alertClass} alert-dismissible fade show`;
    alertElement.role = 'alert';
    alertElement.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    const container = document.querySelector('.container');
    if (container) {
        container.insertAdjacentElement('beforebegin', alertElement);
        
        setTimeout(() => {
            alertElement.remove();
        }, 5000);
    }
}

// ==================== Utilities ====================
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

function formatPrice(price) {
    return new Intl.NumberFormat('fr-FR', {
        style: 'currency',
        currency: 'EUR'
    }).format(price);
}

// ==================== Form Validation ====================
function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return false;
    
    const inputs = form.querySelectorAll('input[required], textarea[required], select[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.classList.add('is-invalid');
            isValid = false;
        } else {
            input.classList.remove('is-invalid');
        }
    });
    
    return isValid;
}

// ==================== Cart Summary ====================
function updateCartSummary() {
    const cartItems = document.querySelectorAll('[data-cart-item]');
    let subtotal = 0;
    
    cartItems.forEach(item => {
        const price = parseFloat(item.dataset.price);
        const quantity = parseInt(item.dataset.quantity);
        subtotal += price * quantity;
    });
    
    const subtotalElement = document.querySelector('[data-subtotal]');
    if (subtotalElement) {
        subtotalElement.textContent = formatPrice(subtotal);
    }
    
    // Update total with shipping and tax
    const shipping = 5.00;
    const tax = (subtotal + shipping) * 0.20;
    const total = subtotal + shipping + tax;
    
    const totalElement = document.querySelector('[data-total]');
    if (totalElement) {
        totalElement.textContent = formatPrice(total);
    }
}

// ==================== Quantity Input Handler ====================
document.querySelectorAll('input[type="number"][name="quantity"]').forEach(input => {
    input.addEventListener('change', function() {
        const max = parseInt(this.max);
        const value = parseInt(this.value);
        
        if (value > max) {
            this.value = max;
            showNotification('Quantité limitée au stock disponible', 'warning');
        }
        
        if (value < 1) {
            this.value = 1;
        }
        
        updateCartSummary();
    });
});

// ==================== Modal Handlers ====================
document.querySelectorAll('[data-bs-toggle="modal"]').forEach(button => {
    button.addEventListener('click', function() {
        const modalId = this.dataset.bsTarget;
        const modal = document.querySelector(modalId);
        if (modal) {
            const bsModal = new bootstrap.Modal(modal);
            bsModal.show();
        }
    });
});
