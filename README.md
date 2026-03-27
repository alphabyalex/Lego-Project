# LEGO Build Generator

A program that generates structured LEGO car building instructions and part lists from natural language descriptions.

---

## Overview

This project allows a user to input a description of a LEGO vehicle (e.g. “yellow Lamborghini Huracan”) and receive:

- A complete step-by-step build plan  
- A structured parts list  
- Validation feedback on build quality  

The system focuses on producing realistic, buildable designs inspired by official LEGO Speed Champions sets.

---

## What It Does

- Converts text prompts into LEGO vehicle builds  
- Generates structured, multi-step instructions  
- Produces a full parts inventory with quantities  
- Enforces a constrained part system (no invalid pieces)  
- Evaluates builds using a rule-based validation system  

---

## How It Works (User Perspective)

1. Enter a prompt describing a vehicle (e.g. “yellow Lamborghini Huracan”)  
2. Click **Generate**  
3. The system:
   - Designs a build plan  
   - Generates step-by-step instructions  
   - Resolves required parts  
   - Validates structural quality  
4. Output includes:
   - Final build JSON  
   - Validation results  
   - Total piece count  
   - Readable instructions  

All builds are currently generated as **small-scale LEGO vehicles by default**.

---

## Setup

This project requires an OpenAI API key.

### 1. Set your API key

#### Mac/Linux:
```bash
export OPENAI_API_KEY="your_api_key_here"


## Limits

This project is still an early-stage system and has several current limitations:

- **No visual output**: Builds are text-based only (no images or 3D rendering yet)  
- **Inconsistent quality**: Some builds may be underbuilt or vary in structural density  
- **Approximate realism**: Designs are inspired by real vehicles but not exact replicas  
- **Limited part system**: Uses a constrained set of LEGO parts and does not yet support full inventory or colors  
- **No inventory awareness**: Cannot adapt builds based on a user’s available pieces  

### Goals

- Add visual rendering of builds (images or 3D models)  
- Improve consistency and structural density across outputs  
- Enhance realism and vehicle-specific shaping  
- Expand part library and introduce color support  
- Support inventory-aware and optimized builds  