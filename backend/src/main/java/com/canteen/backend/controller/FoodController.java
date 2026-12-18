
package com.canteen.backend.controller;

import org.springframework.web.bind.annotation.*;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class FoodController {

    @GetMapping("/health")
    public Map<String, String> health() {
        return Map.of("status", "Smart Canteen Backend is Running!");
    }

    @GetMapping("/foods")
    public List<Map<String, Object>> getFoods() {
        return List.of(
            Map.of("id", 1, "name", "Veg Burger", "category", "Snacks", "price", 50),
            Map.of("id", 2, "name", "Pizza", "category", "Fast Food", "price", 100),
            Map.of("id", 3, "name", "Sandwich", "category", "Snacks", "price", 40),
            Map.of("id", 4, "name", "Masala Dosa", "category", "South Indian", "price", 60),
            Map.of("id", 5, "name", "Cold Coffee", "category", "Drinks", "price", 45)
        );
    }
}
