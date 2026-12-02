>>> PageNumber 1

# राष्ट्रीय आयुर्विज्ञान आयोग
# National Medical Commission

## (Office of Director)

**दूरभाष/ Phone** : 25367033/35/36/37/41  
25366650,1800111154

**ई-मेल/ E-mail** : admin@nmc.org.in

**वेबसाइट/ Website** : www.nmc.org.in

**पॉकेट-14, सेक्टर-8, द्वारका,**  
**फेस-1, नई दिल्ली-110077**

**Pocket- 14, Sector- 8, Dwarka,**  
**Phase - 1, New Delhi-110077**

---

**F.No. D-130024/07(1)/2022/NMC/DMMP/029526**

**Date: 12th Aug, 2022**

To,

The Directors/Principal/Deans  
All the Govt. /Private Medical Colleges/  
Medical Colleges of Deemed Universities  
All States & UTs

**Sub: Implementation of NIC Aadhaar Enabled Biometric Attendance System (AEBAS), Hospital Management System (HMS) in all medical colleges and Connecting CCTV feed to Command and Controls Center at NMC.**

Dear Madam/Sir,

I am directed to refer NMC letter no. D-130024/07/2022/NMC/DMMP/028293 dated 01st August, 2022 on the subject mentioned above. In further continuation, please find below additional information related to AEBAS and HMS implementation in all Medical Colleges & Hospitals (MCHs) and sharing of patients registration data with NMC's command and control room for smooth implementation :-

i) Detailed guidelines for API integration of Patient Registration Module of your MCH's Hospital management information system with NMC Dashboard at Annexure-1.

ii) Further Additional information regarding implementation of NIC solution for Aadhaar Enabled Biometric Attendance System (AEBAS) for Medical Colleges under NMC at Annexure-2.

iii) Please note that correct URL for getting ABDM Health Facility ID is https://facility.abdm.gov.in/.

iv) User manual for health facility Configuration, OPD registration and OPD Configuration for onboarding into patient registration module of e-hospital for the willing MCHs only at Annxure-3.

v) This issues for your kind information and urgent necessary action in the matter.

---

Page 1 of 2


---


>>> PageNumber 2

vi) For above purpose, the attached Google form (https://bit.ly/3SIjYyS) to be filled by 12 PM on 15 Aug, 2022 without fail.

2. Please treat this as most IMPORTANT and URGENT.

3. This Issues with the approval of Secretary, NMC.

Encl: As above.

Copy forwarded for necessary information and action to:

Yours Sincerely,

Braval

(Pankaj Agrawal)  
Director

1. The ACS/Principal Secretaries/Secretaries, Deptt. Of Medical Education of all States/UTs

2. DME of all States/ UTs

3. PPS to Hon'ble Chairman, NMC

---

Page 2 of 2


---


>>> PageNumber 3

# Annexure-1

## Hospital Management Information System (HMIS) Integration with NMC Dashboard

NMC Dashboard will provide a consolidated picture of all Medical Colleges. Medical Colleges may be using different HMIS applications. The objective of NMC Dashboard is to provide a seamless and unified view of OPD and IPD transactions happening in medical colleges. Patient Level data will be sent from each HMIS application for OPD and IPD initially. Data for other modules like Lab, OT, etc. will be added later on.

**HMIS 1**
- Medical College 1
- Medical College 2
- Medical College 3

**HMIS ... n**

**NMC Dashboard**

**HMIS 2**
- Medical College 1
- Medical College 2

**HMIS 3**

NMC Dashboard will pull and sync data from multiple HMIS Applications

To enable the viewing of data on NMC Dashboard, Multiple HMIS applications need to integrate with dashboard by submitting basic details and getting HMIS ID. The list of NMC Medical Colleges using the HMIS should be submitted in prescribed format so that they may be displayed at dashboard. The details include the API endpoint that will be exposed by HMIS to share the data with dashboard. NMC Dashboard will use this API to sync data, consolidate it and display at Dashboard.

<table>
<tr>
<td><strong>Get HMIS<br>Code</strong></td>
<td><strong>Submit<br>onboarded<br>Medical<br>Colleges List</strong></td>
<td><strong>HMIS to<br>develop API<br>to sync data</strong></td>
<td><strong>NMC<br>Dashbaord<br>calls data<br>sync API</strong></td>
<td><strong>Data made<br>available at<br>Dashboard</strong></td>
</tr>
</table>

### NMC Dashboard Integration Process


---


>>> PageNumber 4

# Medical College - HMIS and NMC Dashboard Integration Steps

1. To get ABDM Health Facility ID, visit https://facility.abdm.gov.in/ and follow the instructions.

In case of any issue, please contact Shri Ashish Agnihotri of NHA/ABDM; Mobile: +91-8800328879.

2. Every HMIS has been given a unique code, like,

<table>
<tr>
<th>HMIS CODE</th>
<th>HMIS NAME</th>
</tr>
<tr>
<td>001</td>
<td>eHospital</td>
</tr>
<tr>
<td>002</td>
<td>NextGen eHospital</td>
</tr>
<tr>
<td>003</td>
<td>e-Sushrut</td>
</tr>
</table>

To get code for your HMIS, please send mail to vaibhav.khokhar@nic.in

3. The details of HMIS being used in Medical College should be sent on mail to vaibhav.khokhar@nic.in in the following format:

<table>
<tr>
<th>MEDICAL COLLEGE NAME</th>
<th>ABDM HEALTH FACILITY ID</th>
<th>HMIS HEALTH FACILITY ID</th>
<th>HMIS CODE</th>
<th>HMIS NAME</th>
<th>STATE LGD CODE</th>
<th>STATE LGD NAME</th>
<th>DISTRICT LGD CODE</th>
<th>DISTRICT LGD NAME</th>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</table>

All location codes like state and district should be LGD compliant. To get the LGD code for state and district, please visit https://lgdirectory.gov.in/

4. Frequency of data exchange will be hourly/6 hourly/ 12 hourly etc. NMC Dashboard will pull data from API Endpoint provided by Medical College. The API to provide data will be developed by Medical College through HMIS developer.

5. To open the port for data exchange in secure manner, please provide following details:

   a. API endpoint

   b. Public IP (if hosted outside NICNET) / Private IP (if hosted within NICNET)

   c. Port

   d. Credentials to access the API

      i. Client id

      ii. Client secret

      iii. Token endpoint URL

6. De-duplication of data will be done on the bases of UHID for a given health facility id (Medical College).

7. Module Codes used:

<table>
<tr>
<th>Module Code</th>
<th>Module Name</th>
</tr>
<tr>
<td>01</td>
<td>OPD REGISTRATION</td>
</tr>
<tr>
<td>02</td>
<td>IPD (including Admission, Discharge, Transfer)</td>
</tr>
</table>


---


>>> PageNumber 5

# API Specification for Data syncing with NMC Dashboard

API endpoint: hmis.nmc.com (API endpoint to be shared by HMIS)

Method: GET

**"Inputs in Request Header":**

```json
"hfidABDM": "IN0710000001", // either hfid ABDM or hfid HMIS must be sent
"hfidHMIS": "66", // either hfid ABDM or hfid HMIS must be sent
"fromDate":"25/05/2022 00:00:00", // DD/MM/YYYY HH:MM:SS time is inclusive
"toDate":"29/05/2022 23:59:59" // DD/MM/YYYY HH:MM:SS time is inclusive
"Content-Type": "application/json"
"Authorization": "bearer: token obtained from token endpoint"
```

**"Output":** {

```json
"metadata": {
    "code": 200,
    "message": "transaction successful",
    "timestamp": "02/04/2020 19:12:15",
    "version": "1.0.0"
},
"result":[
    {
        "from_date":"25/05/2022 00:00:00",
        "to_date":"25/06/2022 23:59:59",
        "hf_id_hmis":"66", // either hfid ABDM or hfid HMIS must be sent
        "hf_id_abdm": "IN0710000001", // either hfid ABDM or hfid HMIS must be sent
        "health_facility_name":"Andhra Hospital", // required
        "module_wise_kpi": [
            {
                "module_code":1,
                "module_name": "OPD",
                "hmis_code": 002,// required. Refer HMIS Codes listed in table above ,
                "opd_count": 2, // required. Count of data returned in below listed patient details array
                "patient_details":[
                    {
                        "patient_name": "Harsh Tyagi", // required
                        "patient_age": 32, // *required
                        "address": "319 B, Pocket - N, Sarita Vihar, New Delhi - 110076", // required
                        "patient_abha_id": "",
                        "patient_identification_proof":"Aadhaar Card",
                        "patient_identification_number":"302545687895",
                        "patient_mobile_number": "8945465478",
                        "transaction_type":1,//(1=new, 2= Revisit, 3=Casualty), required
                        "uhid_number" : "20220000587", // required
                        "department_visited_name": "", // required
                        "department_visited_code": "", // required
                        "datetime_of_transaction": "25/05/2022 05:26:45" // required
                    },
```


---


>>> PageNumber 6

# Patient Registration and Transaction Data

```json
{
  "patient_name": "Atul Kumar", // required
  "patient_age": 20, // *required
  "address": "319 B, Pocket - N, Sarita Vihar, New Delhi - 110076", // required
  "patient_abha_id": "",
  "patient_identification_proof":"Aadhaar Card",
  "patient_identification_number":"402545687897",
  "patient_mobile_number": "9945465465",
  "transaction_type":1,//(1=new, 2= Revisit, 3=Casualty), required
  "uhid_number" : "20220000587", // required
  "department_visited_name": "", // required
  "department_visited_code": "", // required
  "datetime_of_transaction": "25/05/2022 05:26:45" // required
},
]
},

{
  "module_code":2,
  "module_name": "IPD",
  "hmis_code": 002,//(001- eHospital, 002 - NextGen eHospital) , required,
  "ipd_count": 1, //required. Count of data returned in below listed patient details array
  "patient_details":[
    {
      "patient_name": "Harsh Tyagi", // required
      "patient_age": 32, // required
      "address": "319 B, Pocket - N, Sarita Vihar, New Delhi - 110076", // required
      "patient_abha_id": "",
      "patient_identification_proof":"Aadhaar Card",
      "patient_identification_number":"302545687895",
      "patient_mobile_number": "8945465478",
      "transaction_type":1,//(1=admission, 2= discharge, 3=transfer) , required
      "uhid_number" : "20220000587", // required
      "admission_number" : "45548544", // required
      "department_admitted_name":"", // required
      "department_visited_code": "", // required
      "datetime_of_transaction":"25/05/2022 05:26:45" // required
    }
  ]
}
]
}
]
}
```


---


>>> PageNumber 7

# Annexure-2

## Additional information regarding to implementation of NIC solution for Aadhar Enabled Biometric Attendance System (AEBAS) for Medical Colleges under NMC

This in continuation of NMC letter no F.no D-130024/07/2022/NMC/DMMP/028293 dated 01st Aug 2022,queries were raised from various Medical colleges in WhatsApp group formed for implantation of NMC IT projects.

1. NMC is setting up portal at https://central.nmcindia.ac.in for monitoring of attendance, probable date of hosting is 22nd August 2022.

2. College may start onboarding on this portal after launch of the portal.

3. Only STQC certified biometric authentication devices may be used for marking attendance in AEBAS system. List of STQC certified devices is available at https://attendance.gov.in/faq/compatible_devices . Medical Colleges may arrange for procurement, installation and configuration of STQC certified devices directly from market by following due process of procurement. While procuring devices from any vendor Medical Colleges may procure with detailed terms and conditions to ensure smooth after sale support for at least 3 year warranty period.

4. College may use NICSI empaneled agencies attach in the letter dated 1st Aug 2022. NICSI has contracted with vendors with detailed terms and conditions to ensure compliance of 3 years warranty and after sale services. If required and deem fit, NICSI may be approached at pi@nicsi.nic.in (011-22900533, 22900548) and Health-NICSI@nic.in (011- 22900508).

5. There are queries regarding using existing devices. Medical College may analyze the cost of repair/maintenance /rollout/warranty etc. in comparison to cost of procurement of new devices with 3 years warranty as per NICSI empanelment or any other sources.


---


>>> PageNumber 8

# User Manual

## NextGen eHospital

**Ministry of Health  
and Family Welfare  
Government of India**

---

**NextGen  
e Hospital**

---

## Health Facility Configuration

---

**Ministry of Health  
and Family Welfare  
Government of India**

**NextGen  
e Hospital**

---

**Annexure-3**


---


>>> PageNumber 9

# DOCUMENT RELEASE NOTE:

## Health Facility Configuration

| Version | 1.0 |
|---------|-----|
| Date of Release | 01 June, 2022 |
| Department | NextGen eHospital and ORS Division, NIC |

---

**Ministry of Health**  
**and Family Welfare**  
**Government of India**

**NextGen**  
**Hospital**

---

Health Facility Configuration  
Page 2


---


>>> PageNumber 10

# Table of Contents

1. Introduction

2. Home Page

3. Login

4. Forgot Password

5. Nodal Officer Home Page after Login

6. Health Facility Configuration

   i. Department Unit Configuration

   ii. Configure Units

   iii. Configure Registration Charge and Logo

7. Register users

8. Building Configuration

   i. Hospital Building Infrastructure

---

**Ministry of Health**  
**and Family Welfare**  
**Government of India**

**NextGen Hospital**

---

Health Facility Configuration

Page 3


---


>>> PageNumber 11

# NextGen eHospital

**Ministry of Health  
and Family Welfare  
Government of India**

---

# User Manual for NextGen eHospital Configuration

## 1. Introduction

**Nodal Officer** of the Health Facility receives Login Credentials on approval of on boarding request. Nodal Officer needs to Login using the provided credentials and configure the health facility to make different modules functional. The processes to configure the health facility is as described below.

## 2. Visit the homepage of application

The NextGen eHospital URL is https://nextgen.ehospital.nic.in. Following screen will appear.

---

<table>
<tr>
<td colspan="3">☎ +01-7850030040</td>
<td>Login | eHospital Onboard |</td>
</tr>
<tr>
<td colspan="2">
<strong>NextGen</strong><br>
Ministry of Hoch<br>
and Forty Welfare<br>
--<br>
<strong>e Hospital</strong>
</td>
<td></td>
<td>Home | Dashboard | About the | User Manual: Gallery - | Contact Lis</td>
</tr>
<tr>
<td colspan="2">
<strong>सबका साथ<br>
सबका विकास</strong>
</td>
<td></td>
<td></td>
</tr>
<tr>
<td colspan="2">
<strong>सबका विश्वास</strong>
</td>
<td></td>
<td>
<strong>आजादी का<br>
अमृत महोत्सव</strong>
</td>
</tr>
<tr>
<td colspan="2">
<strong>सबका प्रयास</strong>
</td>
<td></td>
<td></td>
</tr>
<tr>
<td colspan="3" rowspan="2">O<br>O<br>+</td>
<td><strong>About Us</strong></td>
</tr>
<tr>
<td>Under the Digital India initiative of the Ministry of Electronics & Information Technology, Government of India, National Informatics Centre (NIC) has developed the eHospital, e-BloodBank and ORS (Online Registration</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td>System) applications<br><br>The eHospital application is the Hospital Management Information System (HIMIS) for internal workflows and processes of hospitals eHospital is a</td>
</tr>
<tr>
<td></td>
<td colspan="2"></td>
<td>one-stop solution which helps in connecting patients, hospitals and doctors on a single digital platform</td>
</tr>
</table>

**Figure 1**

---

**Health Facility Configuration**  
Page 4


---


>>> PageNumber 12

# Ministry of Health and Family Welfare Government of India

<div style="text-align: right;">
<strong>NextGen Hospital</strong>
</div>

---

3. Login using the credentials of Nodal Officer or any other user who has roles to configure OPD Module.

- ☑ Enter Username.
- ☑ Enter Password.
- ☑ Enter the Captcha Code.
- ☑ Click on the LOGIN button.

<table>
<tr>
<th>☐ support-ngehenpital@tic et + 491-7859030040</th>
<th>Login | cHospital Onboard</th>
</tr>
<tr>
<td>NextGen and Fart ly Weitare € Hospital</td>
<td>Home Dasnerard About Us User Marcas Gabery . Contactus: Code Directory</td>
</tr>
</table>

**Password .** Forget?

**Captcha \***

nkmrp ⟳

**LOGIN**

---

**NICHTKO**  
.screenrec

**Figure 2**

---

Health Facility Configuration  
<div style="text-align: right;">Page 5</div>


---


>>> PageNumber 13

# Health Facility Configuration

**Ministry of Health and Family Welfare**  
**Government of India**

**NextGen Le Hospital**

---

4. User can reset the password by clicking on Forgot Password.

- ☑ Enter User id
- ☑ Click on Forgot link
- ☑ OTP Will be received on registered mobile number
- ☑ Verify OTP
- ☑ Enter new password
- ☑ Confirm new password
- ☑ Click of Set Password Button.

---

<table>
<tr>
<th></th>
<th></th>
<th></th>
<th>Login 1 cHospital Onboard</th>
<th>Balve Ticket</th>
<th></th>
</tr>
<tr>
<td>Ministry of Hours:<br>and farty Wetars</td>
<td>NextGen Hospital</td>
<td></td>
<td>Home Dashboard</td>
<td colspan="2">About US Lier Manuals Gallery ¥ Contact us Code Directory</td>
</tr>
</table>

---

**Sowfav 14854**

**OTF**

**RESEND OTP**

---

**Figure 3**

---

**NIC**  
@ screenrec

---

**Page 6**


---


>>> PageNumber 14

# Ministry of Health and Family Welfare  
**Government of India**

**NextGen Hospital**

---

## 5. Following Screen will appear on successful login by Nodal Officer:

☑ Nodal Officer will see different tabs.

☑ **Generate Health ID.**

☑ **Health Facility Configuration** contains the configurations which are necessary for making any module (like OPD/IPD) functional.

☑ Module Specific configurations tabs will appear based on modules requested by health facility. e.g. OPD Configuration, OPD Clinic OPD Registration and Billing tab is visible as the healthfacility has selected OPD Module.

☐ 

---

support-ngehospital@nic.in | +91-7059939940

---

☑ **Sarkna**

---

<table>
<tr>
<td>Generate Health ID</td>
<td>Health Facility Configuration</td>
<td>OPD Clinic:</td>
</tr>
<tr>
<td colspan="3">OPD Registration</td>
</tr>
</table>

---

**NIC** Certme

**Figure 4**

screenrec

---

**Health Facility Configuration**  
**Page 7**


---


>>> PageNumber 15

# Ministry of Health and Family Welfare Government of India

**NextGen Hospital**

## 6. Health Facility Configuration

### i. Department Unit Configuration:

**Select Department Configuration Required:** If health Facility has multiple Departments like Medicine, EYE, Cardiology, etc. this should be selected asYes. If Department is not needed like in small health facilities/clinics, then the option should be selected as No.

**Select Unit Configuration Required:** If Departments function in different Units like in super specialty hospitals, then this option should be set as Yes. Otherwise set as No.

---

**Hospital Administration**

- Department Unit Configuration :selected:
- Manage-SHere
- Building Configuration :unselected:

**CONFIGURE DEPARTMENTS** | **CONFIGURE UNITS** | **CONFIGURE REGISTRATION CHARGE AND LOGO**

---

### CONFIGURE DEPARTMENTS

Biomedical Engineering | Bootybica | Bizataknica | Eliodounalo ps :selected: | Cardiology | Centre for Community Viaciona | College of Nursing

Entupidology Metabolism & Diabetes | Financial Division | Forensic Medicine and Toxicology

Nephrology | Nuclear Magnetic Resonance Imaging | Obstetrica and Gynaecology

Out-patient-service | Paediatric Surgery | Pathology | Pharmacology | Physiology | Physical Medicine & Rehabilitation | Psychiatry | Radio Diagnosis

Surgical Disciplines | Transplant Immunology & Immunogenetics | Translation Medicine (Blood Bank) | Urology | CTVS/Cardiac | Dental | Ayurveda

Number and Chat cense | ENT

---

### DEPARTMENTS MAPPING STATUS

<table>
<tr>
<th>SR NO</th>
<th>DEPARTMENT</th>
<th>ACTIVE STATUS</th>
<th>OPD</th>
<th></th>
<th>Gender Specific Configuration Required</th>
<th>Age Specific Configuration Required</th>
</tr>
<tr>
<td>1</td>
<td>Anneatheoiology</td>
<td>:selected:</td>
<td>:selected:</td>
<td>:selected:</td>
<td>:unselected: Yoa :selected: No</td>
<td>:unselected: Yas :selected: No</td>
</tr>
<tr>
<td>2</td>
<td>Anatomy</td>
<td>:selected:</td>
<td>:selected:</td>
<td>:selected:</td>
<td>:unselected: :selected: No</td>
<td>:unselected: Yes :selected:</td>
</tr>
<tr>
<td></td>
<td>Biochemistry</td>
<td>:selected:</td>
<td>:selected:</td>
<td>:selected:</td>
<td>:unselected: Yes :selected: No</td>
<td>:unselected: Yes :selected: Não</td>
</tr>
<tr>
<td></td>
<td>Caldology</td>
<td>:selected:</td>
<td>:selected:</td>
<td>:selected:</td>
<td>:unselected: Yea :selected: No</td>
<td>:unselected: :selected: No</td>
</tr>
<tr>
<td>5</td>
<td>Medicne</td>
<td>:selected:</td>
<td>:selected:</td>
<td>:selected:</td>
<td>:unselected: Yea :selected: No</td>
<td>:unselected: :selected:</td>
</tr>
<tr>
<td>6</td>
<td>Paedaties</td>
<td>:selected:</td>
<td>:selected:</td>
<td>:unselected:</td>
<td>:unselected: :selected: No</td>
<td>:unselected: Yes :selected: No</td>
</tr>
<tr>
<td>7</td>
<td>Cansalty</td>
<td>:selected:</td>
<td>:selected:</td>
<td>:unselected:</td>
<td>:unselected: :selected:</td>
<td>:unselected: :selected: Na</td>
</tr>
</table>

---

**ADD/UPDATE departments**

**Figure 5**

screenrec

---

**Health Facility Configuration** | **Page 8**


---


>>> PageNumber 16

# Ministry of Health and Family Welfare  
Government of India

**NextGen Le Hospital**

---

## ii. Configure Units:

☑ Select Department.

☑ Select Unit.

☑ Click on the Add/Update Unit.

☑ Selected Departments and Units shown in available units.

---

### Hospital Administration

**Department Unit Configuration**

**CONFIGURE DEPARTMENTS** | **CONFIGURE UNITS** | **CONFIGURE REGISTRATION CHARGE AND LOGO**

---

## CONFIGURE UNITS

Manage Units  
Building Configuration

**Anatomy**  
**Anatomy Unit**

---

## AVAILABLE UNITS

<table>
<tr>
<th></th>
<th>Unit Name</th>
<th>Status</th>
<th>Update</th>
</tr>
<tr>
<td>1.</td>
<td>anstormy</td>
<td>☑</td>
<td>☑</td>
</tr>
<tr>
<td>2</td>
<td>anacomy Unit</td>
<td>☑</td>
<td>☑</td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</table>

---

**Figure 6**

---

Health Facility Configuration  
Page 9


---


>>> PageNumber 17

# Ministry of Health and Family Welfare Government of India

## iii. Configure Registration Charge and Logo:

☑ Select the Basic Registration Charges (Rs.).

☑ Choose File- Browse the health facility logo.

☑ Click on save button.

---

**NextGen**  
**Hospital**

---

**CONFIGURE DEPARTMENTS** | **CONFIGURE UNITS** | **CONFIGURE REGISTRATION CHARGE AND LOGO**

**Hopital Administrativa**

☐ Department Unit Cornersboe

**CONFIGURE REGISTRATION CHARGE AND LOGO**

Manage Users

**10**

**Choose File**

Blanding Configuration

---

**NIC**  
**Nationit**

---

**Health Facility Configuration**

**Figure 7**

screenrec

**Page 10**


---


>>> PageNumber 18

# Ministry of Health and Family Welfare
## Government of India

## NextGen Hospital

---

## 7. Manage Users: Nodal Officer of health facility will register users for his health facility.

- **Enter Name, Gender, Date of Birth**
- **Select User Type:** e.g. Doctor, Nurse, Registration Desk Operator, etc.
- **Enter Mobile Number and Email ID.**
- **Select User ID (Auto Generate).**
- **Select Department:** e.g. Biochemistry, Anatomy, Anesthesiology, etc.
- ✓ **Assign Roles:** the roles assigned will be visible to the user on login. So a combination of menus which need to be shown to the user should be selected.
- ✓ **Correct Mobile number of the user should be provided. Password will be sent on SMS to this number. This mobile number will also be used to send OTP for resetting password.**

---

### User Registration

**Department Unit Configuration**

**Mr** | **Mais**

**Manage Users**

| **Login Type** * | **Mobile Number** .* | **Email** | **User ID** - | **Auto Generate** | - |
|---|---|---|---|---|---|

**Blending Configuration**

**ASSIGN ROLES**

*Il (bei loges credentials mit do Sent lo above mobile and emat*

<table>
<tr>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>1</td>
<td>Gowww-11054</td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>3</td>
<td>Kapel LUSE7</td>
<td></td>
</tr>
<tr>
<td></td>
<td>Noera: 14831</td>
<td></td>
</tr>
<tr>
<td>5</td>
<td>Fiatul_14858</td>
<td></td>
</tr>
</table>

### Health Facility Menus **X**

☐ **Select All Menus**

- ☐ Health Facility Configuration
- ☐ OPD Registration
- ☐ OPD Clinic
- ☐ Generate Health ID
- ☐ OPD Configuration

<table>
<tr>
<td><strong>Date of birth</strong></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>02/02/1399</td>
<td>31/12/2037</td>
<td>☑</td>
<td>☑</td>
</tr>
<tr>
<td></td>
<td>31/12/2032</td>
<td>☑</td>
<td>☑</td>
</tr>
<tr>
<td>33/01/1900</td>
<td>31/12/2029</td>
<td>☑</td>
<td>☑</td>
</tr>
<tr>
<td>08/12/1906</td>
<td>01/12/2039</td>
<td>☑</td>
<td>☑</td>
</tr>
<tr>
<td>13/03/1199</td>
<td>28/12/2025</td>
<td>☑</td>
<td>☑</td>
</tr>
</table>

---

**NICH**

**Figure 8**

---

**Health Facility Configuration** | **Page 11**


---


>>> PageNumber 19

# Ministry of Health
# and Family Welfare
# Government of India

# Le NextGen Hospital

**8. Building Configuration -> Hospital Building Infrastructure:** This link is used to manage health facility building infrastructure. The following screen will appear:

☑ Nodal Officer should configure health facility building infra.

☑ Multiple Buildings, Blocks, Floors and Rooms can be added.

☑ This configuration will be used to select location. e.g. in OPD Roster, only those rooms will appear which are configured here.

**Building Type:**

☑ Multi Block

Sarkna 0

## Hospital Building Infrastructure

₾ Hospital Administration

Department unit Configuration

Manage Users

| Building Type | ☑ Multi Block | ☐ Single Block |
|---------------|---------------|----------------|

Buông Name+

Floor Horne*

Room Names

---

NIC

**Figure 9**

Health Facility Configuration | Page 12


---


>>> PageNumber 20

# Ministry of Health and Family Welfare
## Government of India

## Single Block

**6** Hospital Administration

**Building Type:** Multi Block ☐ Single Block ☑

Department Unit Configuration

Manage Users

**Building Number**

**Capacity Counting**

**Floor Name***

**+**

---

# NextGen Le Hospital

**Sarina**

**...**

## Hospital Building Infrastructure

**Room Name+**

**+**

**+**

---

> NIC

**Figure 10**

**Health Facility Configuration**

> sprecarec

**Page 13**


---


>>> PageNumber 21

# User Manual

# NextGen eHospital

Ministry of Health  
and Family Welfare  
Government of India

NextGen  
e Hospital

---

Ministry of Health  
and Family Welfare  
Government of India

NextGen  
e Hospital

---

# OPD Registration


---


>>> PageNumber 22

# Ministry of Health and Family Welfare Government of India

# NextGen eHospital

## DOCUMENT RELEASE NOTE:

# OPD Registration

| Version | 1.0 |
|---------|-----|
| Date of Release | 03 June, 2022 |
| Department | NextGen eHospital and ORS Division, NIC |

---

Health Facility Configuration

Page 2


---


>>> PageNumber 23

# Table of Contents

1. Introduction

2. Home Page

3. Login

4. Reset Password

5. Registration Desk Operator Home Page after Login

6. Patient Registration

7. Casualty/Emergency Registration

8. Update Registration

9. Patient Summary Report

10. Patient Visit Details Report

11. Daily Collection Report

12. Consolidate MIS Report

13. Duplicate Registration Slip

---

**Ministry of Health**  
**and Family Welfare**  
**Government of India**

**NextGen Hospital**

---

Health Facility Configuration

Page 3


---


>>> PageNumber 24

# User Manual for NextGen eHospital Configuration

**Ministry of Health and Family Welfare**  
**Government of India**

**NextGen eHospital**

---

**1. Introduction:** OPD Registration module is used to Register patients and view MIS Reports related to OPD Registration.

**2. Visit the homepage of application.** The NextGen eHospital URL is https://nextgen.ehospital.nic.in. Following screen will appear.

---

<table>
<tr>
<td>
<strong>NextGen</strong><br>
Ministry of Health<br>
and Family Welfare<br>
Government of India<br><br>
<strong>eHospital</strong>
</td>
<td></td>
<td>
<strong>Home</strong> | <strong>Dashboard</strong> | <strong>About Us</strong> | <strong>User Manual</strong> | <strong>Gallery</strong> | <strong>Contact us</strong>
</td>
</tr>
<tr>
<td>
<strong>सबका साथ</strong><br>
<strong>सबका विकास</strong>
</td>
<td></td>
<td></td>
</tr>
<tr>
<td>
<strong>सबका विश्वास</strong><br><br>
<strong>सबका प्रयास</strong>
</td>
<td>
<strong>आजादी का</strong><br>
<strong>अमृत महोत्सव</strong>
</td>
<td></td>
</tr>
</table>

---

## About Us

Under the Digital India initiative of the Ministry of Electronics & Information Technology, Government of India, National Informatics Centre (NIC) has developed the eHospital, e-BloodBank and ORS (Online Registration System) applications.

The eHospital application is the Hospital Management information System (HMIS) for internal workflows and processes of hospitals. eHospital is a one-stop solution which helps in connecting patients, hospital and doctors on a single digital platform.

---

**Figure 1**

---

**Health Facility Configuration**

**Page 4**


---


>>> PageNumber 25

# Ministry of Health and Family Welfare
## Government of India

# NextGen e-Hospital

---

3. Login using the credentials of Nodal Officer or any other user who has roles to configure OPD Module.

☑ Enter Username.

☑ Enter Password.

☑ Enter the Captcha Code.

☑ Click on the LOGIN button.

<table>
<tr>
<th>support egehospital@nic in L +01-7850930040</th>
<th>Login || enfosphal Onboard</th>
</tr>
<tr>
<td>NextGen Ministry of Health and Forady Meltare e Hospital</td>
<td>Home Dashboard About US User transals Gasery * Contact US Code Directory</td>
</tr>
</table>

---

**Pasman** *

**Forget?** @

**Cazicha** .

**nkmrp**

---

**Figure 2**

screenrec

---

**Health Facility Configuration**

Page 5


---


>>> PageNumber 26

# Health Facility Configuration

**Ministry of Health  
and Family Welfare  
Government of India**

**NextGen  
Le  
Hospital**

---

## 4. User can reset the password by clicking on Forgot Password

☑ Enter User id

☑ Click on Forgot link

☑ OTP Will be received on registered mobile number

☑ Verify OTP

☑ Enter new password

☑ Confirm new password

☑ Click of Set Password Button.

---

<table>
<tr>
<td></td>
<td></td>
<td><strong>Login | eHospital Onboard</strong></td>
</tr>
<tr>
<td><strong>NextGen</strong><br>zad Fanty Weitere<br><strong>Hospital</strong></td>
<td></td>
<td>Home Dashboard About LG Liger Manuala Contact Li Cone Directory</td>
</tr>
</table>

**OFF**

**RESEND OTH**

---

**NIC**  
& scroen rec

**Figure 2**

---

**Health Facility Configuration**

Page 6


---


>>> PageNumber 27

# Ministry of Health
# and Family Welfare
# Government of India

# NextGen
# Le
# Hospital

## 5. Following Screen will appear on successful login by Nodal Officer:

☑ Nodal Officer will see different tabs.

☑ **Generate Health ID.**

☑ **Health Facility Configuration** contains the configurations which are necessary for making any module (like OPD/IPD) functional.

☑ Module Specific configurations tabs will appear based on modules requested by health facility. e.g. OPD Configuration, OPD Clinic OPD Registration and Billing tab is visible as the healthfacility has selected OPD Module.

☐ 4. 401-7550990040

Sarkna

---

Generate Health ID | Heaith Pacity Cannyuraliten

**+**

CIPD Registrutinn

---

**NIC**

screenrec

**Figure 4**

---

**Health Facility Configuration**

Page 7


---


>>> PageNumber 28

# Ministry of Health
# and Family Welfare
Government of India

**NextGen Le Hospital**

## 6. New Registration: Patient Registration Page will open as shown below.

✓ The Registration parameters configured in OPD Registration will be visible in addition to mandatory parameters.

✓ Parameters in Visit Details section will be as per the configuration of Registration Level in OPD Configuration. E.g. in below screen, registration level is configured as clinic.

✓ Click on Add Referring Patient and Fill the Details: Referring Hospital, Referring Department, Referring Date and Registration Number.

✓ Fill Patient Details: Insurance Scheme Name, Insurance Policy Number, Name, Gender, Date of Birth, Address, etc.

✓ Fill Patient Other Information: Citizenship, Religion, Occupation, Education and Yearly Income.

✓ Fill Covid-19 Patient Details.

✓ Select Patient Visit Details (Select Department/clinic/unit) where patient has to visit.

✓ Click on Register Button.

✓ Registration slip will open on successful registration.

✓ In case of Follow Up Patient: patient can be searched using Mobile Number, Patient Name or Health Facility Registration Number (generated during first visit of patient). The patient details will be auto-filled. Select Patient Visit Details and click on register button.

Registration slip will be opened on successful registration.

---

### PATIENT REGISTRATION

**Parkne Baghorsens Desk**

Search Pattern By: ⦿ 0  Nome  APHAID

**Raports**

**A**

**RAJASTHAN**

**CHOLPOUR**

-

-

**Figure 3**

---

Health Facility Configuration | Page 8


---


>>> PageNumber 29

# Ministry of Health
# and Family Welfare
Government of India

# NextGen
# e Hospital

## 7. Casualty/Emergency Registration :

The Registration parameters configured in OPD Registration for Casualty/Emergency Registration will be visible in addition to mandatory parameters.

✓ Parameters in Visit Details section will be as per the configuration of Registration Level in OPD Configuration. E.g. in below screen, registration level is configured as clinic.

✓ Click on Add Referring Patient and enter the details: Referring Hospital, Referring Department, Referring Date and Registration Number.

✓ Click on the MLC Patient and Fill the Details: Unknown Patient, Brought By, Brought By Name, Brought Dead, 1st MLC Number and Police Station.

✓ Fill Patient Casualty Information: Unknown Patient, Brought By, Brought By Name and Brought Dead.

✓ Fill Patient Details: Mobile Number, Name, DOB, Gender, etc.

✓ Fill the Visit Details: Department and Clinic.

✓ Select Patient Visit Details (Select Department and Clinic) where patient has to visit.

✓ Click on Register Button.

✓ Registration slip will open on successful registration.

✓ In case of Follow Up Patient: Patient can be searched using Mobile Number, Patient Name or Health Facility Registration Number (generated during first visit of patient). The patient details will be auto-filled. Select Patient Visit Details and click on register button. Registration slip will be opened on successful registration.

---

Health Facility Configuration

Page 9


---


>>> PageNumber 30

# Ministry of Health
# and Family Welfare
# Government of India

## CASUALTY PATIENT REGISTRATION

**Sarkna**

---

### Patient Registration Desk

☐ Patient Registration Desk  
☐ Casualty(Emergency Registration  
☐ Update Registrason  
☐ & Reports

**+**

---

**Search Patient By:**

☑ ABHAID  
☐ Heath Facility Registration No  
☐ Mobile  
☐ Namne  
ABHAID

---

☐ Add Referring Patient  
☐ MLC Patient

**Referred Patent Decals** 1

☐ Duplicate Registration Slip

---

### Rateming Hospital +

**NO**  
**Brought Bị**

**4. Mobis humber"**

**Age in Vis \***

M .

**Motif**

**Casusky**

---

### Raterring Department

**Brought Bị Name**

**Dags**

**Casualty Clinic**

---

### Ratuning Data \*

**Patient Casualty laformation**

**NO**

**Patient Detalle**

**& Lasz Name**

**Male**

**Visit Detale**

**RAJASTHAN** - **DHOLPUR**

**Registration No**

**Police Station**

---

**Figure 6**

screen rec

---

<div style="text-align: center;">

**NextGen**  
**Le Hospital**

</div>

---

**Health Facility Configuration**

**Page 10**


---


>>> PageNumber 31

# Ministry of Health and Family Welfare
# Government of India

# NextGen Hospital

## 8. Update Registration: In Update Registration user can update the details of patient by using their UHID.

☑ Fill the Update Patient Data: Enter the UHID.

☑ Click on the Search Button.

---

**Sarkita**

### Update Patient Data

**Patient Registration Desk**

☐ New Registration

Casualty Emergency Registration

☑ Update Registration

**Begreb**

☐ Reports

**4**

Duplicate Registration Sio

---

**Figure 7**

screenrec

---

Health Facility Configuration

Page 11


---


>>> PageNumber 32

# Ministry of Health and Family Welfare
Government of India

**NextGen Le Hospital**

---

✓ **Update Patient Demographic Details: Mobile Number, Name, Gender, DOB etc.**

✓ **Enter the ABHA ID AND Click on the Verify ABHAI ID Button.**

✓ **Enter the OTP and then ABHA number will show in screen page.**

✓ **Click on the Update Button.**

---

## Update Patient Data

### Patient Registration Desk

- New Registration
- Casualty/Emergency Registration  
- ☐ Update Registration  
- ☐ Reports +
- Duplicate Registration

**Patient Demographic Details**

| Mobile No.   | Gender | Guardian Name  | Address              |
|--------------|--------|----------------|----------------------|
| 7456857977   | M      | Neeraj         | Milay Nama           |
|              | Male   | 11/04/1992     | ....... 50           |
|              |        | Enter Guardian Name | $-29 Pandev Nagar    |
|              | DELHI  | EAST           |                      |

**ABHA ID:** 20220000002

**Figure 8**

*screenshot*

---

**Health Facility Configuration**  
Page 12


---


>>> PageNumber 33

# Ministry of Health
# and Family Welfare
# Government of India

# NextGen e Hospital

## V 9. Patient Summary Report: This report display patient count (New and Revisit) in a particular clinic.

Click on Patient Summary Report.

---

### Summary Report

**Patient Registration Desk**

☑ **New Registration**

05/08/2022 | 05/08/2022 | Generain Summary | Blevet

**Casualty Emergency Registratioo**

**Update Registration**

☐ **Report**

**Daily Surtmary Report**

**Patent Visit Summary Report**

**Dally Colecbon Report**

**Consolidated MiS Raport**

**Duplicate Registration Sig**

---

**Figure 9**

*Screenrec*

---

Health Facility Configuration

Page 13


---


>>> PageNumber 34

# Ministry of Health and Family Welfare
## Government of India

☑ Enter the Start Date and End Date.

☑ Click on the Generate Summary.

☑ Following screen will appear:

0f663310-06ef-4388-a3da-c1409839f21b

- 100% +

**SARKNA**

### OPD Summary Report Clinic Wise

**Report Period 08-08-2022 to 08-08-2022**

<table>
<tr>
<th></th>
<th></th>
<th>New Registration</th>
<th>Revisit</th>
<th>Total</th>
</tr>
<tr>
<td></td>
<td>Casualty Clinic</td>
<td>0</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td></td>
<td>Medicine Clinic</td>
<td>0</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td></td>
<td>Casually Clinic</td>
<td>0</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td></td>
<td>Cardiology Clinic</td>
<td>0</td>
<td>0</td>
<td></td>
</tr>
</table>

**Total**  
0 | 0 | 0

---

**Figure 10**

screenrec

---

# NextGen eHospital

Health Facility Configuration

Page 14


---


>>> PageNumber 35

# Ministry of Health
# and Family Welfare
# Government of India

# NextGen e Hospital

**10. Patient Visit Details Report:** This report display patient details (Name, DOB, Gender, etc).

---

## Patient Visit Report

### Patient Registration Desk

☐ **New Registration**

☐ **Casualty Emergency Registration**

**Select Unit** [■]

**Select Camp** [.]

**08/06/2022**

☐ **Update Registration**

☐ **Reports**

☐ **Daily Summary Report**

☐ **Patient Visit Summary Report**

☐ **Daily Collection Report**

**Consolidated M/S Report**

**Duplicate Registration Sio**

**08/08/2022**

**Select Department**

**Select Doctor**

**Reset**

**Generate Summary**

---

**Figure 11**

**screenrec**

---

Health Facility Configuration

**Page 15**


---


>>> PageNumber 36

# Ministry of Health and Family Welfare
# Government of India

# NextGen eHospital

---

☑ Select Date Range, Department, Unit, Clinic and Doctor.

☑ Click on Submit Button.

☑ Visit Details report in following format will appear:

---

**Report Period 08-08-2022 to 08-08-2022**  
**Patient Visit Report**

<table>
<tr>
<th>Patient Narsa</th>
<th>Visa Date</th>
<th>UHID</th>
<th></th>
<th>006</th>
<th>Department</th>
<th></th>
<th>Clinic</th>
<th>Viall Type</th>
</tr>
<tr>
<td colspan="2"></td>
<td colspan="4">The report has no data</td>
<td colspan="3"></td>
</tr>
</table>

**Figure 12**

---

**Health Facility Configuration**  
**Page 16**


---


>>> PageNumber 37

# Ministry of Health and Family Welfare
Government of India

# NextGen e-Hospital

## 11. User Wise Collection Report: This report display Daily Collection Report.

✓ Click on Patient Summary report.

---

**Sarina**

### Daily Collection Report

☐ **Parient Registration Desk**

**New Registration**

08/08/2022 | 08/08/2022 | Sowraw_14854

**Casualty Emergency Regueratian**

**Generate Collection Report**

**Update Registration**

**& Reports**

- Daily Surtuniary Report
- Patient Visit Summary Report
- Deby Colection Report
- Consolidated MIS Repart
- Oupicole Registration Slut

---

**Figure 13**

screenrec

---

**Health Facility Configuration** | **Page 17**


---


>>> PageNumber 38

# Ministry of Health and Family Welfare
## Government of India

☑ Select Date Range.

☑ Select Clinic.

☑ Click on Generate Collection Report Button.

☑ Report in following format will appear:

---

**NextGen** Le **Hospital**

☐ 86756772-3880-4231-8046-50cc3202d5e

100%

**SARKNA**

**Report Period 08-08-2022 to 08-06-2022**

**Daily Collection Report**

<table>
<tr>
<th>Patient Category</th>
<th>Registration Fee</th>
<th>Number of Patient</th>
<th>Amount(Rs.)</th>
</tr>
<tr>
<td colspan="4" style="text-align:center;">This report has no data</td>
</tr>
</table>

---

**Figure 14**

screen rec

---

**Health Facility Configuration**

**Page 18**


---


>>> PageNumber 39

# Ministry of Health and Family Welfare
## Government of India

# NextGen eHospital

## 12. Consolidate MIS Report:

☑ Click on Patient Consolidate MIS Report.

☑ Fill the Consolidate MIS Report: Registration Type, Report Type, Date Range, Department, etc.

**Sarkna**

## Consolidated MIS Report

### Patient Registration Desk

- New Registration
- Casualty Emergency Registration

<table>
<tr>
<td></td>
<td><strong>Summary Report</strong></td>
<td>08/08/2022</td>
<td>08/08/2022</td>
<td>☑ ⊗ 00:00</td>
<td>⊗ 23:59</td>
</tr>
<tr>
<td>Show From</td>
<td></td>
<td colspan="2">Department</td>
<td>Clinic</td>
<td>Select</td>
</tr>
</table>

☐ Update Registration

**Select**

- Daily Summary Report
- Patient Visit Summary Report
- Daily-Collection Report
- **Consolidated MIS Report**
- Duplicate Registration Slip

---

**Generic Summary**

---

**Figure 15**

**Screenrec**

---

**Health Facility Configuration**

**Page 19**

**NIC**


---


>>> PageNumber 40

# Ministry of Health and Family Welfare
## Government of India

☑ Click on Generate Summary Button.

☑ Report in following format will appear:

# NextGen Hospital

**05383808-1bcf-4235-ab97-86699189643a**

**H**

**SARKNA**

## Consolidated MiS Summary Report
**Report Period 08-08-2022 to 08-08-2022**

<table>
<tr>
<th>S.No</th>
<th>Deparme</th>
<th></th>
<th>Feriale</th>
<th></th>
<th>Male</th>
<th>Minor Fersale</th>
<th>Total Paters</th>
</tr>
<tr>
<td colspan="2"></td>
<td></td>
<td colspan="3">The report has no duita</td>
<td colspan="2"></td>
</tr>
</table>

---

**Figure 16**

**screenrec**

---

**Health Facility Configuration**

**Page 20**


---


>>> PageNumber 41

# Ministry of Health
# and Family Welfare
# Government of India

**NextGen Hospital**

---

## 13. Duplicate Registration Slip: Duplicate Registration Slip generate by UHID, Name or Mobile Number.

---

### Patient Search

**Patient Registration Desk**

☐ **New Registration**  
2022000002

**Casualty/Emergency Registration**

**Update Registration**

☐ **Reports**

**Daily Summary Report**

**Patient Wish Summary Report**

**Daily Collection Report**

<table>
<tr>
<td colspan="4"><strong>Patient Entry &nbsp;&nbsp;&nbsp; Date of Birth</strong></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</table>

**Consolidated MIS Report**

**Duplicate Registration Slip**

---

*screenrec*

**Figure 17**

---

**Health Facility Configuration** &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **Page 21**


---


>>> PageNumber 42

# Ministry of Health and Family Welfare
Government of India

# NextGen eHospital

☑ Fill the Patient Search Details: UHID, Name and Mobile Number.

☑ Click in the Search Button.

☑ Patient Details will be shown in screen page.

---

## Patient Search

...

---

☐ **Pacient Registration Desk**

☐ New Registratine

**20220000002**

**Name**

**Mobile Number**

☐ Casualty Emergency Registration

Update Registration

**Search** | **Reset**

☐ **& Reports**

Daily Summary Report

Patient Visit Summary Report

Deity Collection Report

Consolidated MIS Report

---

<table>
<tr>
<th>himne</th>
<th></th>
</tr>
<tr>
<td>1 20220000002 Neeraj Komar M 11/04/1992:00:00:00</td>
<td>7455857977</td>
</tr>
<tr>
<td></td>
<td>lang per page:1. 1-1et</td>
</tr>
</table>

---

Duutical Registration Sap

---

**Figure 18**

escroonrec

---

Health Facility Configuration

Page 22


---


>>> PageNumber 43

# Ministry of Health and Family Welfare
**Government of India**

**NextGen Hospital**

☑ By Click in the Patient UHID a Duplicate slip will be generated in the screen page.

---

## Patient Registration Desk

- ☐ New Registration
- ☐ Casualty Emergency Registration
- ☐ Oposte Registration
- ☐ & Reperti
- Daily Sarmary Report
- Patent Vist Summary Report
- Daily Collection Report
- Consolidated MIS Raport
- Dupricate Registration Sip

**20220000002**

**PaterEUHIS**

---

### Patient Search

**Mobile Number**

**Sarkna**

Sarkna, PHC Chittora, Sarkna, Sarkna, Sepau  
,DHOLPUR, RAJASTHAN, Pin: 328027

thơ thiệt (người ation Nie) : 20220000000

**7456857977**

TIHTI FURT (Roun Na| | NC2, Ground, A Black, DPD Building

**Medicine Clinic**

---

### OUT PATIENT RECORD
**(Duplicate Slip)**

<table>
<tr>
<td>ETF (Name) : Neets) Kumar<br>forum (Depanneet) : Medicine</td>
<td>từ ươ vịt (Fregistration Amount) | Rs: 10</td>
</tr>
<tr>
<td>Thiệt thấyIN Tại! (Chipt Rag Na) : 22220000003</td>
<td>cfAdden : 5-29 Pandan Nagar</td>
</tr>
<tr>
<td>thứhơn sĩ (Hà (Date of Anguebalon) : 11/04/2022 33:52:40<br>( : (Patent Type) | General Patient</td>
<td></td>
</tr>
</table>

**Ihamn per page. 5**

**t-taf1**

---

**Cancel**

**Screenrec**

**Figure 19**

---

**Health Facility Configuration**

**Page 23**


---


>>> PageNumber 44

# User Manual

# NextGen eHospital

**Ministry of Health**  
**and Family Welfare**  
**Government of India**

**NextGen**  
**eHospital**

---

**Ministry of Health**  
**and Family Welfare**  
**Government of India**

**NextGen**  
**eHospital**

---

# OPD Configuration


---


>>> PageNumber 45

# Ministry of Health and Family Welfare Government of India

**NextGen eHospital**

---

## DOCUMENT RELEASE NOTE:

# OPD Configuration

<table>
<tr>
<td>Version</td>
<td>1.0</td>
</tr>
<tr>
<td>Date of Release</td>
<td>27 May, 2022</td>
</tr>
<tr>
<td>Department</td>
<td>NextGen eHospital and ORS Division, NIC</td>
</tr>
</table>

---

OPD Configuration User Manual

Page 2


---


>>> PageNumber 46

# Table of Contents

1. Introduction

2. Home Page

3. Login

4. Forgot Password

5. Add/Update OPD Clinic

6. Configure OPD Registration Parameters

7. Configure OPD Registration Level

8. Configure OPD Roster

9. Revisit Fee

---

**Ministry of Health**  
**and Family Welfare**  
**Government of India**

**NextGen Hospital**

---

OPD Configuration User Manual

Page 3


---


>>> PageNumber 47

# OPD Configuration

**Ministry of Health  
and Family Welfare  
Government of India**

**NextGen  
Hospital**

---

## 1. Introduction: 

Configuration specific to OPD Module is performed in this module. It includes managing OPD Clinics, OPD Registration Level, OPD Roster and Revisit Fee

## 2. Visit the homepage of application. Following screen will appear:

| | 4 +01-7850030040 | | Login \| cHospital Onboard   Beise Ticket |
|---|---|---|---|
| **NextGen**<br>Wiristry of Hoets<br>BIG Family Wettare<br>--<br>€<br>**Hospital** | | Home   Dashboard   About Us   User Manuals   Gatery .   Contact us |
| **सबका साथ**<br>**सबका विकास**<br>**सबका विश्वास**<br>**सबका प्रयास** | | **आजादी का**<br>**अमृत महोत्सव** |
| + + | | **About Us**<br><br>Under the Digital India initiative of the Ministry of Electronics & Information Technology, Government of India, National Informatics Contre (NIC) has developed the Hospital, e-BloodBank and ORS (Online Registration System) applications<br><br>The eHospital application is the Hospital Management Information System (HMIS) for interniat workflows and processes of hospitals. eHospital is a one-stop solution which helps in connecting patients, hospitals and doctors on a single digital platform<br><br>screenrec |

**Figure 1**

---

**OPD Configuration User Manual**  
**Page 4**


---


>>> PageNumber 48

# Ministry of Health and Family Welfare
Government of India

# NextGen Hospital

3. Login using the credentials of Nodal Officer or any other user who has roles to configure OPD Module.

☑ Enter Username.

☑ Enter Password.

☑ Enter the Captcha Code.

☑ Click on the LOGIN button.

☑ Click on the Forget Password if user(s) forget the password.

<table>
<tr>
<th></th>
<th>53 support-ngahospitakinc in | 4 -91-7859939940</th>
<th>Login: | ersogpeat Onbogen | gabe Ticket</th>
</tr>
<tr>
<td></td>
<td><strong>NextGen</strong></td>
<td></td>
</tr>
<tr>
<td>Ministry of Hozty</td>
<td><strong>@ Hospital</strong></td>
<td>Home Dashboard About L' User Manual Gallery . Contact Is Code Directory</td>
</tr>
</table>

**Username .**

**Password .**

**Forgat7**

**Captcha .**

**nkmrp 0**

**LOGIN**

**Figure 2**

NIC screenrec Carta

---

**OPD Configuration User Manual**

Page 5


---


>>> PageNumber 49

# Ministry of Health and Family Welfare Government of India

**NextGen Le Hospital**

4. User can reset the password by clicking on Forgot Password.

☑ Enter User id

☑ Click on Forgot link

☑ OTP Will be received on registered mobile number

☑ Verify OTP

☑ Enter new password

☑ Confirm new password

☑ Click of Set Password Button.

---

<table>
<tr>
<td colspan="3">☐ | 4 -91-7059939940 Login: IeHospeel Onboard ! Baise Ticket</td>
</tr>
<tr>
<td>Hettry of Heati</td>
<td>NextGon e Hospital</td>
<td>Home Dashboard About Us Laser Manuala Callary Contact Lis Code-Directory</td>
</tr>
</table>

---

**Spwtav 14854**

**OTP**

**RESEND OTE**

**Figure 3**

screenrec

---

**OPD Configuration User Manual** | Page 6


---


>>> PageNumber 50

# Ministry of Health and Family Welfare Government of India

**NextGen Hospital**

## 5. Add/Update/View OPD Clinic:

- ☑ Select Department (in case Department Configuration required is selected as Yes in health facility Configuration other Department option will not be visible).

- ☑ Enter Clinic Name.

- ☑ Enter Registration slip tagline: This tagline will be printed in OPD Registration Slip.

- ☑ Click on Save Clinic Button.

- ☑ List of added clinics is displayed.

- ☑ Select Existing clinic to update.

---

### Sarkas

### OPD CLINIC

**OPD Configuration**

Configure Clinic

Department ..

Clinic Name *

Registration Slip Tagline

Configure Patient Registration Form

Roster Configuration

<table>
<tr>
<th colspan="2">Sr. No. Department</th>
<th>Registration Slip Tagline</th>
<th></th>
<th></th>
</tr>
<tr>
<td></td>
<td>Cardiology Candidody Clinic</td>
<td>Cantadogy Canic Tiagine</td>
<td>☑</td>
<td>☑</td>
</tr>
<tr>
<td></td>
<td>Medicine Medicine Clinic</td>
<td>Patient has to bring his/her next OPD card for followup</td>
<td>☑</td>
<td>☑</td>
</tr>
<tr>
<td colspan="2">Casualty Casualty Clinic</td>
<td>Casualty Clinic Tagline</td>
<td>☑</td>
<td>☑</td>
</tr>
</table>

--

1-2 of 3

---

**Figure 4**

Boreunrec

---

**OPD Configuration User Manual**

**Page 7**


---


>>> PageNumber 51

# Ministry of Health and Family Welfare Government of India

**NextGen Hospital**

## 6. Configure OPD Registration Parameters: Registration Parameters that will be visible at Registration page can be configured using this option.

Check (Tick) the registration parameters that needs to be displayed at registration page.

### Add and Configure OPD Registration Parameters

**OPD Configuration**

- Configure Caric
- Configure Patient Registration Form
- Raster Configuration
- Revisit Fee

<table>
<tr>
<th>New Registration</th>
<th>Casualty Registration</th>
<th>Registration Level</th>
</tr>
<tr>
<td></td>
<td>☐ Check/ Uncheck All</td>
<td></td>
</tr>
<tr>
<td></td>
<td>☑ Mobile Number</td>
<td>Title ☑  First Name ☐  ☐</td>
</tr>
<tr>
<td></td>
<td>☑</td>
<td>☑ Age is More  Age in Days ☐ ☑</td>
</tr>
<tr>
<td></td>
<td>☑</td>
<td>☑ State  District ☐</td>
</tr>
<tr>
<td></td>
<td>☑ Middle Name</td>
<td>☑ Guardian Relationship  Guardian Name  Email ☑ ☑</td>
</tr>
<tr>
<td></td>
<td>Insurance Scheme ☑</td>
<td>☑ Patient Consent  Pincode ☑  Citizenship ☑</td>
</tr>
<tr>
<td></td>
<td>Occupation ☑</td>
<td>☑ Education  Yearly Income ☑</td>
</tr>
</table>

**Save**

---

*screenrec*

**Figure 5**

---

OPD Configuration User Manual  
Page 8


---


>>> PageNumber 52

# Ministry of Health and Family Welfare
Government of India

# NextGen Hospital

==

Sarkna

...

## Add and Configure OPD Registration Parameters

**OPD Ceafigurative** - New Registration | Casually Registration | Registration Level

Configure Clinic

Configure Patient Registration Form

Roster Configuration

Rovisit Fee

<table>
<tr>
<th colspan="2">:unselected: Check/ Uncheck All</th>
<th></th>
<th colspan="2"></th>
</tr>
<tr>
<th></th>
<th>:selected: Mobile Number</th>
<th>:selected: Tão</th>
<th>:selected: Gandat</th>
<th>:selected: First Name</th>
</tr>
<tr>
<td></td>
<td>:selected: Data Of Barth</td>
<td rowspan="2">:selected: Age In Yrs<br>:selected: Stata</td>
<td>:selected: Age in Months</td>
<td>:selected: Age in Days</td>
</tr>
<tr>
<td></td>
<td>:selected: Address</td>
<td>:selected:</td>
<td>:unselected: Middle Name</td>
</tr>
<tr>
<td></td>
<td>:unselected: Guardian Relationship</td>
<td>:unselected: Guardian Name</td>
<td>:unselected: Email</td>
<td>:unselected: Insurance Schente</td>
</tr>
<tr>
<td></td>
<td>:unselected: Patient Consent</td>
<td>:unselected: Pincode</td>
<td>:unselected: Citizenship</td>
<td>:unselected: Occupation</td>
</tr>
<tr>
<td colspan="2">:unselected: Education</td>
<td>:unselected: Yearly Income</td>
<td></td>
<td></td>
</tr>
</table>

Save

screenrec

**Figure 6**

---

OPD Configuration User Manual

Page 9


---


>>> PageNumber 53

# Ministry of Health and Family Welfare Government of India

# NextGen e Hospital

## 7. Configure OPD Registration Level: Patient can be registered at different levels via Department/Clinic/Room/Practitioner.

✓ If Registration level is selected as Practitioner, then Practitioner's name will be displayed at Registration Page and Registration Desk Operator will have the option to register the patient to a particular practitioner.

✓ If registration Level is selected as Room, then only room no. will be visible to Registration Desk Operator at Registration Page. Practitionerwill be automatically assigned based on OPD Roster.

✓ Similarly, in case of Department/Unit/Clinic; practitioner will be auto-assigned to patient based on OPD roster.

✓ Nodal officer should select registration level as per the requirement of health facility.

---

**Sarkiss**

**Add and Configure OPD Registration Parameters**

<table>
<tr>
<td>& OPD Configuration<br>Configure Choke<br>Configura Pattant Registration Tım<br>Roster Configuration</td>
<td>Hew Registration<br>Casually Registration<br>Blogistrution Levei<br>☐ department<br>☐ tham<br>☐ practitioner</td>
</tr>
</table>

**Figure 7**

---

**OPD Configuration User Manual**

**Page 10**


---


>>> PageNumber 54

# Ministry of Health and Family Welfare Government of India

**NextGen eHospital**

---

## 8. Configure OPD Roster: OPD Roster maps practitioners' of a department to clinic and rooms based on their duty assignment at the health facility.

☑ Click on OPD Roster menu. Following screen will appear

---

**Sarkon**

### OPD ROSTER

☐ **OPD Configuration**

☐ **Configure Clinic**

**Select Department** | **Select Canic.** | **Search**

☐ **Configure Patient Registration Form**

☐ **Roster Configuration**

☐ **Revisk Fed**

---

screenrec

**Figure 8**

---

OPD Configuration User Manual | Page 11


---


>>> PageNumber 55

# Ministry of Health and Family Welfare
Government of India

<div style="text-align: right;">

**NextGen eHospital**

</div>

---

☑ **Select the Department and Clinic**

☑ **Click on the Search Button**

**Sarkna**

## OPD ROSTER

### OPD Configuratina

| Configure Clinic | Casualty | Casualty Clinic | - | Search | From | To |
|-----------------|----------|-----------------|---|--------|------|-----|
| ☐ Configura Patiam Registration Form | | | | | | |
| ☐ Roster Configuration | | | | | 18/04/2022 | 31/12/2026 |
| ☐ Revisit Few | | | | | | |

---

screenrec

**Figure 9**

---

**OPD Configuration User Manual**

<div style="text-align: right;">

**Page 12**

</div>


---


>>> PageNumber 56

# OPD ROSTER

**Ministry of Health  
and Family Welfare  
Government of India**

**NextGen  
Hospital**

---

☑ Select the Clinic for which roster is to be configure and click on New Roster button. Following screen appears:

**Sarina**

## OPD ROSTER

**OPD Configuration**

☐ Conspira Clinic  
☐ Casualy  
☐ Casualty Clinic  
☐ Seanh  
Fram  
Tm

Configure Patiant Registration Form  
18/04/2022  
31/12/2028

**Roster Configuradoa**

☐ Ravisk Foo

Entar a des langs ·

---

### ADD OPD ROSTER

**Days**  
Select Days .

**Rooms**  
Griact Rooms .

**Doctors**  
Select Doctors *

**+**

---

screenrec

**Figure 10**

---

**OPD Configuration User Manual**  
**Page 13**


---


>>> PageNumber 57

# Ministry of Health and Family Welfare
# Government of India

# NextGen Hospital

✓ **Select Date range for which OPD Roster will be applicable.**

✓ **Select Days, Rooms and Practitioners/Doctors.**

**Click on Save Roster**

✓ **View OPD Roster:** Click on View button to see existing Roster. It can be updated in case of changes in roster. Its details will be displayed as below:

---

## Sarana

## OPD ROSTER

☐ OPD Configurativa

☐ Configur Palinie Registration Form

☐ Rocher Configeentoa

**Casualty**

**Casualty Clinic**

<table>
<tr>
<th>From</th>
<th></th>
<th></th>
</tr>
<tr>
<td>18/04/2022</td>
<td>31/12/2028</td>
<td>-</td>
</tr>
</table>

**16/04/2022 - 31/12/2028**

## ADD OPD ROSTER

**Days:** Mon, Tue, Wed, Thu, Fri, Sat. Sum

**Rooms:** CRIOPD, Ground, Casualty Building

**Doctors:** Dr Ramesh Singh

☑ +

+

---

**Figure 11**

Screen rec

---

**OPD Configuration User Manual**

**Page 14**


---


>>> PageNumber 58

# 9. Revisit Fee

Hospital can configure revisit fee duration Day wise and Current Calendar Year wise. Hospital can configure revisit fee Day wise or Current Calendar wise as per requirement.

## Configure Revisit Fee Duration

### Days wise:

- ☑ Select Revisit Days and Revisit Fee.
- ☑ Click on the save button.
- ☑ Following screen will display.

---

**OPD Configuration**

**Configure Revisit Fee Duration :**

- ☑ Configure Clinic
- ☐ Configure Patient Registration Form
- ☐ Register Configuration

---

**Configure Revisit Fee Duration**

Revisit Days

---

<div style="display: flex; justify-content: space-between; align-items: center; margin-top: 50px;">
  <div style="text-align: left;">
    <p><strong>Ministry of Health<br>and Family Welfare<br>Government of India</strong></p>
  </div>
  <div style="text-align: right;">
    <p><strong>NextGen<br>Hospital</strong></p>
  </div>
</div>

---

**Figure 12**

---

**OPD Configuration User Manual**

**Page 15**


---


>>> PageNumber 59

# Ministry of Health and Family Welfare
## Government of India

---

☑ **Current Calendar Year wise:**

☑ **Select Revisit Fee.**

☑ **Click on the save button.**

☑ **Following screen will display.**

---

## ₾ OPD Configuration

**Configure Revisit Fee Duration :**

- ☐ Configure Clinic
- ☐ Configure Patient Registration Form
- ☐ Revisk Fre

☐ Days  
☑ Current Calendar Year  
**10**

---

## NextGen Le Hospital

---

**Sarana**

### Configure Revisit Fee Duration

![screenrec]

**Figure 13**

---

OPD Configuration User Manual

Page 16


---

