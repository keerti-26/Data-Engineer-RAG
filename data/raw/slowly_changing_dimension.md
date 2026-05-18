What are slowly changing dimensions (SCD)?
Slowly changing dimensions are all about how you manage changes to dimensional data over time in your data warehouse or analytics system.

In your data warehouse, you’ll often have records—like a product, customer, or location—that stay tied to the same natural key (like a product ID), but the details are constantly shifting: names change, prices adjust, features are added or removed.

The way you choose to model these changes determines what your business can actually measure. Get it right, and you discover powerful data insights. Get it wrong, and your metrics become unreliable.

Let’s say you’re a product leader rolling out feature updates every few months. If your database isn’t capturing each version of that bundle, you’ll have no way of knowing which SKU combo actually drove results or whether a mid-year tweak quietly killed your conversions.

That’s why SCDs matter. They provide the historical context you need to connect changes over time with performance, helping you see what’s working and what’s not.

Key features of slowly changing dimensions
Historical tracking: Handles attribute changes over time. Some SCD types preserve history (e.g., old values, change dates), while others overwrite data.

Natural keys: Each record is tied to a natural key. This is something that uniquely identifies a business entity and doesn’t change over time. 

Versioning: To keep track of when changes occur, SCDs often include metadata to track start and end dates, version numbers, or active/inactive flags. 

Trend analysis: By preserving historical changes, SCDs allow you to analyze trends over time.