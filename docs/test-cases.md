# 📄 Test Documentation - BabyRefil

## 🌐 Test Environment and Data

### System URL

- **Test Environment:** `https://babyrefil.vercel.app`

### Available Plans

| Plan | Price (per delivery) | Main Details |
| --- | --- | --- |
| **Essencial** | R$ 119,90 | 2 premium diaper packages, 4 wet wipes packages, 1 ointment |
| **Conforto** (Popular) | R$ 219,90 | 4 premium diaper packages, 6 hypoallergenic wipes, 2 premium ointments, gifts |
| **Completo** | R$ 319,90 | 6 ultra-soft diaper packages, 8 hypoallergenic wipes, 3 premium ointments, care kit, gift, free shipping |

### 📍 Test Data: Delivery Address

| Field | Value |
| --- | --- |
| **Postal Code** | `04534-011` |
| **Street** | Rua Joaquim Floriano |
| **Number** | 1000 |
| **Complement** | 17o andar |
| **Neighborhood** | Itaim Bibi |
| **City** | São Paulo |
| **State** | SP |

### 💳 Test Data: Credit Cards

| Scenario | Brand | Number | CVV | Expiry |
| --- | --- | --- | --- | --- |
| **Valid** (Success) | Visa | `4242424242424242` | `182` | (Any future date) |
| **Invalid** (Insufficient Funds) | Mastercard | `5555555555554444` | `182` | (Any future date) |

---

## 🧪 Test Cases: Subscription Flow

---

### CT001: Successful Subscription (Complete Flow)

### **Objective**

Validate the successful subscription flow from plan selection to payment confirmation.

### **Prerequisites**

1. User has **Valid (Visa)** card data.
2. User has valid personal and address data.

| Step | Action | Expected Result |
| --- | --- | --- |
| 1 | Click the "Assinar Agora" button. | User is directed to the plan selection step. Must display **Essencial, Conforto and Completo** plans. |
| 2 | Select an available plan (e.g., "Essencial") and proceed. | User is directed to the recurrence selection step. |
| 3 | Select a recurrence (e.g., "Mensal") and proceed. | Price is updated according to selection. User is directed to the personal data step. |
| 4 | Fill all required personal data and address fields with valid information and proceed. | User is directed to the payment step. |
| 5 | Fill all payment fields with **Valid (Visa)** card data from test data. | - |
| 6 | Submit the payment form (click "Confirmar Pagamento"). | 1. Payment is processed successfully.
2. User is redirected to the subscription confirmation page.
3. The confirmation page displays the plan summary and estimated delivery date.
4. Order number must be displayed in format **BR1761410590280**. |

---

### CT002: Subscription with Payment Failure (Insufficient Funds)

### **Objective**

Validate system error handling when payment is declined due to insufficient funds.

### **Prerequisites**

1. User has **Invalid (Insufficient Funds)** card data.
2. User has valid personal and address data.

| Step | Action | Expected Result |
| --- | --- | --- |
| 1 | Click the "Assinar Agora" button. | User is directed to the plan selection step. Must display **Essencial, Conforto and Completo** plans. |
| 2 | Select an available plan (e.g., "Essencial") and proceed. | User is directed to the recurrence selection step. |
| 3 | Select a recurrence (e.g., "Mensal") and proceed. | Price is updated according to selection. User is directed to the personal data step. |
| 4 | Fill all required personal data and address fields with valid information and proceed. | User is directed to the payment step. |
| 5 | Fill all payment fields with **Invalid (Insufficient Funds)** card data from test data. | - |
| 6 | Submit the payment form (click "Confirmar Pagamento"). | 1. Payment is declined.
2. User remains on the payment screen.
3. The following notification must be displayed:
"**Transação não autorizada. Entre em contato com o emissor do cartão.**" |

---