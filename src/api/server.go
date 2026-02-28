package main

import (
	"encoding/json"
	"fmt"
	"log"
	"net/http"
)

type Contract struct {
	ID        string  `json:"id"`
	Candidate string  `json:"candidate"`
	Rate      float64 `json:"rate"`
	Status    string  `json:"status"`
}

func contractHandler(w http.ResponseWriter, r *http.Request) {
	// Mock secure handling of contracting data
	contract := Contract{
		ID:        "ct-101",
		Candidate: "John Doe",
		Rate:      85.0,
		Status:    "Active",
	}

	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(contract)
	fmt.Println("Served contract details for ct-101")
}

func main() {
	http.HandleFunc("/api/contract", contractHandler)
	
	port := ":8080"
	fmt.Printf("Starting Contracting API server on %s\n", port)
	if err := http.ListenAndServe(port, nil); err != nil {
		log.Fatal(err)
	}
}
