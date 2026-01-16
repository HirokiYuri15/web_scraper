HTML1 = """
<div class="container">
    <div class="product featured new on_sale" id="prod-123" data-price="299">
        <h2 class="title">Gaming Laptop</h2>
        <img src="laptop. jpg" alt="Gaming Laptop" class="product-image">
        <a href="https://store.com/laptop" class="btn primary" target="_blank">Buy Now</a>
        <p class="description">High performance laptop</p>
    </div>
    
    <div class="product" id="prod-456" data-price="89">
        <h2 class="title sale">Wireless Mouse</h2>
        <img src="mouse.jpg" alt="Mouse">
        <a href="https://store.com/mouse" class="btn">View Details</a>
        <p>Ergonomic design</p>
    </div>
    
    <div class="product clearance" id="prod-789">
        <h2 class="title">USB Cable</h2>
        <a class="btn secondary">Out of Stock</a>
    </div>
</div>
"""

HTML2 = """
<div class="store">
    <div class="category" id="electronics">
        <h2>Electronics</h2>
        <div class="product" data-id="1">
            <h3 class="name">Laptop</h3>
            <p class="price">$999</p>
            <p class="stock">In Stock</p>
        </div>
        <div class="product" data-id="2">
            <h3 class="name">Mouse</h3>
            <p class="price">$29</p>
            <p class="stock">Out of Stock</p>
        </div>
    </div>
    
    <div class="category" id="books">
        <h2>Books</h2>
        <div class="product" data-id="3">
            <h3 class="name">Python Guide</h3>
            <p class="price">$49</p>
            <p class="stock">In Stock</p>
        </div>
        <div class="product" data-id="4">
            <h3 class="name">Web Scraping Pro</h3>
            <p class="price">$59</p>
            <p class="stock">In Stock</p>
        </div>
    </div>
</div> '''