# Dylem licence

Dylem is commercial software. Using it is governed by the End User Licence Agreement below (plans: Indie, Team, Business; free trial). Copyright (c) 2026 Dylem. All rights reserved.

# Dylem End User License Agreement (EULA)

Version 4.0, effective 28 November 2026 (the date these terms start to apply). Applies to Dylem 0.1.0 and later.

This agreement is between you (the person or organization installing or using Dylem, "you") and Mateus Trajano,
Brazil, the author of Dylem, who, being a minor, acts assisted by a legal guardian, Carlos António Trajano da Silva ("we", "us").
By installing, copying or using Dylem, or by buying a plan, you accept these terms.
If you do not accept them, do not install or use Dylem.

## 1. What you get

1.1 **License.** While your subscription is active and paid, we grant you a non-exclusive, non-transferable,
revocable license to install and use Dylem within the limits of the plan you bought (section 2). The license ends
when your subscription ends; Dylem then stops working until you subscribe again.

1.2 **Trials and early versions.** A free trial, or any version below 1.0.0, is licensed for evaluation. It may
stop working, change or be withdrawn at any time. Sections 2.4, 3 and 4 apply to trials as well.

1.3 **Ownership.** Dylem is licensed, not sold. We and our licensors keep all rights, title and interest in Dylem,
including copyrights, trade secrets and trademarks. Every right not expressly granted is reserved.

1.4 **Subscriptions and billing.** Every plan is a monthly subscription, charged at the start of each month at the
price shown on the checkout page, taxes included where the page says so. It renews
each month until you cancel.

1.5 **Payments.** Dylem is sold by Dodo Payments, our reseller and merchant of record: Dodo Payments sells you the
subscription, takes the payment, handles tax, refunds and chargebacks, and its own terms apply to the purchase. We
never see or store your card details.

1.6 **Cancelling.** You can cancel at any time in the Dodo Payments customer portal (https://customer.dodopayments.com)
or from the link in your receipt email. Cancelling stops future renewals; you keep access until the end of the month
already paid. If a payment fails, access may be suspended until it is paid.

1.7 **Right of withdrawal.** A purchase made online can be withdrawn within 7 days of the purchase (Brazilian
Consumer Code, art. 49), and within 14 days in the European Union, the United Kingdom and other places whose law
gives that right, for a refund through the Dodo Payments customer portal or the receipt email. Otherwise payments
are non-refundable, except where the law requires a refund or where we cannot provide Dylem for a significant part
of a paid month.

1.8 **Price changes.** We may change a plan's price with at least 30 days' notice by email. The new price applies
from your first renewal after the notice; if you do not agree, cancel before then.

1.9 **Licence checks.** Dylem checks your licence key with Dodo Payments when it starts and every 12 hours. Without a
connection, the last good check lasts 7 days.

1.10 **Add-ons.** You may write, use and share add-ons made through Dylem's add-on system (`docs/extending.md`), as
long as they do not get around licence checks, plan limits or the credit rule (section 3), and carry none of Dylem's
own files beyond the pieces they change. Add-ons run with your own rights on your computer: use only ones you trust.

## 2. Plans

Each licence key belongs to one plan. A **seat** is one named natural person using Dylem on one computer.

2.1 **Indie.** For one natural person acting for themselves only: one seat, one computer. Not for use by, for, or
on behalf of any company, organization, employer or client business. If you work for or with a company on the
project you use Dylem for, Indie does not fit: choose Team or Enterprise.

2.2 **Team.** For a company or organization whose total revenue (with every company it controls, is controlled by
or shares control with) is no more than US$250,000 in any calendar month. Many seats on one monthly bill, one key
per seat. Includes priority support.

2.3 **Enterprise** (called Business in older versions of this agreement). For any company or organization, with no
revenue limit, and the only plan that may run Dylem on shared or automated machines (section 2.4). Bought on the
website: at least 10 seats, at the price per seat shown at checkout. Each seat is one computer, a person's or a
machine's, with its own licence key. Includes the Proof Services in section 2.7.

2.4 **Shared and automated machines.** An Indie or Team key may run Dylem only on the seat holder's own computer,
for that person's own work. Running Dylem on a server, a CI or build system, a background service, a virtual
machine or remote desktop shared by several people, or behind any tool, script, website or AI agent that lets other
people (or their programs) use it, needs an Enterprise plan, with a seat for each such machine. Dylem
refuses to run an Indie or Team key on machines it recognizes as shared; that refusal does not make any other shared
use allowed. A virtual machine or sandbox (for example Windows Sandbox) that runs on the seat holder's own computer
and is used only by that person counts as that person's own computer, during a trial and after it.

2.5 **Choosing the right plan.** You must buy the plan that fits your real use, and move to the right one, by
upgrading before the next renewal, as soon as your use or revenue outgrows it. Everything you tell us or Dodo
Payments to choose or price a plan (who you are, who you work for, revenue, employees, seats, machines) must be true.

2.6 **Checks on use.** On our written request, at most once every 12 months, you will confirm in writing, within
30 days, the facts that decide your plan, with reasonable evidence. We keep what you send confidential.

2.7 **Proof Services (Enterprise).** Each month, each full 10 Enterprise seats gives one service request; unused
requests end with the month. A request, sent with the `dylem service` command from a computer activated with one of
the company's Enterprise keys (its seats are the company's active Enterprise keys), is one of: (a) a Proved Port of one program or module of up to 2,000 lines into another language Dylem writes, with Dylem's proof result (for a Python program: Dylem's own form of it, proved equal to it for every input, and the port written from that form and checked on inputs; for programs in compiled languages such as C, C++, Rust or Go: the port, checked on inputs, with Dylem's proof answer, which today is usually "not settled");
(b) a Same-Behaviour Review of up to 50 code changes (each an old and a new version of a file); (c) an Ending Report of up to 2,000 lines.
We deliver within 10 business days, through the same command (`dylem service status` and `dylem service get`); a
request we could not run at all is not counted. Each result is what Dylem proves, as proved; an answer of "not
settled" or "no answer", given with its reason, is a delivered result. Your code is used only for your request, not
shared, and deleted 30 days after delivery.

## 3. Credit: say your project uses Dylem

3.1 Every project, product, program, package, service or published work you make, change, translate, rewrite or
check with Dylem's help, on any plan, must say so where its users can see it, for as long as you distribute or
offer it: the words "Made with Dylem" (or "Uses Dylem") with a link to the Dylem website, in its README, credits,
about screen, documentation or website. A closed program may put it in its about screen or documentation only.

3.2 The credit must not suggest that we endorse your project, and you may not use Dylem's name or logo in any other
way without our written consent.

3.3 This applies to work made with Dylem's help after you accepted these terms. Private work nobody else receives
needs no credit until you share or publish it.

## 4. What you may not do

You may not, and may not let anyone else:

a. copy, sell, rent, lease, lend, sublicense, publish or distribute Dylem, its installer, its files or a licence key,
   or offer Dylem as a hosted service;
b. reverse engineer, decompile or disassemble Dylem, except where applicable law expressly allows it despite this
   restriction, and then only as far as that law allows;
c. remove or change any copyright, license or attribution notice;
d. get around, disable, patch or study the licence checks, the plan limits, the integrity seals or the usage limits
   (with debuggers, disassemblers, memory editors, traffic interceptors or any other means), or share a licence key or
   an installed copy between people or computers (section 7 says what Dylem then does);
e. make, share or use a cracked, patched or unlicensed copy of Dylem, or keys or tools that unlock it;
f. use Dylem in breach of any law, including export-control and sanctions laws.

## 5. Breaking the plan rules, lying, and piracy

5.1 **What this covers.** Each of these is a "Serious Breach": giving false facts to get or keep a plan or price;
using a plan that does not fit your real use (section 2) and not upgrading; running an Indie or Team key on shared or
automated machines; leaving out the credit of section 3 after a written reminder and 30 days to add it; and anything
in section 4(a), 4(d) or 4(e), including distributing or using pirated copies of Dylem; and using Dylem against
section 6.1 or 6.2, above all analyzing, translating or rewriting a program you have no right to (for example someone
else's game or application) and using, publishing or selling what Dylem made from it.

5.2 **Unpaid use.** For a Serious Breach you must pay every fee you would have paid on the plan that fits your real
use, for the whole time the breach lasted, at the prices then in force, plus interest and costs of collection as the
law allows.

5.3 **Agreed damages.** In addition, you agree that a Serious Breach causes us harm that is hard to measure (lost
sales, enforcement work, harm to the product's value), and you agree to pay agreed damages for it of up to
US$50,000 (fifty thousand US dollars) per Serious Breach, in an amount set by us or by the court in proportion to the
breach's seriousness, length, number of people or machines involved, and whether it was deliberate. Both parties
agree this is a reasonable estimate of that harm, not a penalty. Where the law limits such amounts (for example
articles 412 and 413 of the Brazilian Civil Code, or consumer law), the amount is reduced to the most the law allows.

5.4 **Legal action.** We may take legal action to recover what sections 5.2 and 5.3 provide for, to stop the breach,
and for any other remedy the law gives, including under Brazil's Software Law (Law 9,609/1998) and Copyright Law
(Law 9,610/1998). We may also end your license at once (section 12), without refund.

5.5 **Honest mistakes.** If you tell us yourself, before we find it, that your plan no longer fits, and move to the
right plan within 30 days, we will only ask for the price difference from the day you tell us, and section 5.3 does
not apply.

## 6. Programs you analyze

6.1 Dylem reads programs (source code or Windows programs), turns them into p-code, descriptions and rewrites, follows
that p-code ("Run"), and proves whether two programs do the same thing or whether one ends ("proofs"). **You are
solely responsible for having the right to analyze, translate and rewrite every program, file and input you give
Dylem**, including any license terms of that program that forbid analysis, decompiling or translation, and for
complying with the law of your country (copyright, computer misuse, privacy and data-protection law).

6.2 Use Dylem only for lawful purposes: understanding, testing, teaching, debugging, porting your own code, security
research you are authorized to perform, and similar. Do not use Dylem to infringe intellectual property, to defeat
copy protection or license enforcement you have no right to defeat, or to build or improve malicious software.

6.3 **Translations are not clean-room rewrites.** What Dylem makes from a program is derived from that program. Where
the program belongs to someone else, its owner's rights extend to what Dylem makes from it. Dylem's rewrites are mechanical:
they keep the original program's structure, order and constants, so a rewrite can be traced back to the program it
came from.

6.4 **Run is not a security sandbox.** Do not run untrusted programs except on a computer you can afford to lose.

## 7. One key, one computer; self-protection

Each licence key works on one computer, identified by an id Windows gives that computer when Windows is installed.
Dylem's files are signed when they are built. At every start, before every job, and regularly while it runs, Dylem
checks that its own files still match that signature, that its key belongs to this computer (the saved licence,
including its plan, is sealed to this computer, so an edited or copied one does not count), that the computer's clock
was not set back, and that the machine fits the plan.

What Dylem does in each case:
- **A debugger or a cracking tool is open:** Dylem does not run until that tool is closed. Nothing is removed.
- **One of its files is missing or cannot be read** (for example, quarantined by an antivirus): Dylem asks you to
  reinstall it. Nothing is removed.
- **The machine needs a Business plan** (section 2.4): Dylem does not run there. Nothing is removed.
- **Its files were changed** (confirmed twice, a few seconds apart, while no Dylem installer is running), **or a key
  or an install was copied to another computer:** Dylem frees that computer's place on the key, permanently destroys
  its own engine files on that computer, and shows a warning at every start. Only a fresh install restores it.

These checks affect only Dylem's own install folder and settings, never your other files or programs. Reinstalling
Windows or replacing the main board gives the computer a new id; write to us and we will free the old place.

If a check ever stops a copy you bought and did not alter, write to us and we will free your key's place, or Dodo
Payments will refund the month in question.

## 8. Third-party components and downloads

8.1 Dylem contains open-source components listed in `THIRD_PARTY_NOTICES.md`, licensed to you under their own
licenses; nothing here limits your rights under them.

8.2 The first time you use a language, Dylem downloads that language's official compiler or interpreter from its
publisher, checked against the publisher's own checksum where one is published. Those tools are licensed to you by
their publishers under their own licenses. Dylem does not include or copy any Microsoft files.

## 9. Updates and privacy

9.1 Dylem checks for, downloads and installs updates from our release server. Updates are covered by this agreement
unless they come with their own terms.

9.2 Dylem works on your computer and does not send the programs you analyze, their inputs or what it makes from them
to us. See `PRIVACY.md`.

## 10. No warranty

DYLEM IS PROVIDED "AS IS" AND "AS AVAILABLE", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, ACCURACY AND NON-INFRINGEMENT. Dylem's descriptions, rewrites and
proofs are automated results that can be incomplete or wrong; a proof holds only for the program as Dylem read it. Do
not rely on them as the only basis for safety-critical, medical, legal, financial or security decisions.

## 11. Limitation of liability

TO THE MAXIMUM EXTENT PERMITTED BY LAW: (a) WE ARE NOT LIABLE FOR ANY INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL OR
PUNITIVE DAMAGES, OR FOR LOST PROFITS, REVENUE, DATA OR GOODWILL, ARISING FROM DYLEM OR THIS AGREEMENT, EVEN IF
ADVISED OF THEIR POSSIBILITY; AND (b) OUR TOTAL LIABILITY FOR ALL CLAIMS IS LIMITED TO THE AMOUNT YOU PAID FOR DYLEM
IN THE 12 MONTHS BEFORE THE CLAIM. Some places do not allow some of these exclusions; there, they apply only as far as
the law allows.

## 12. Indemnity and ending this agreement

12.1 You will defend and hold us harmless from claims by third parties arising from programs, files or inputs you
analyzed with Dylem, or from your breach of sections 2 to 6.

12.2 This agreement lasts until it ends. It ends automatically if you break it; we may also suspend or end your
license for a breach, refunding any unused paid month pro rata unless the breach is a Serious Breach. You may end it
by cancelling your subscription and deleting every copy of Dylem. When it ends you must stop using Dylem and delete
it. Sections 3, 5, 6, 10, 11, 12 and 13 survive, as does any amount already owed.

## 13. General

a. **Law and courts.** The law of Brazil governs this agreement, without regard to its conflict-of-law rules. A
   consumer may bring a claim at the courts of their own home (Brazilian Consumer Code, art. 101); for every other
   claim, the courts of our domicile in Brazil have exclusive jurisdiction. Before any claim, you agree to write to us
   first and give us 30 days to solve it.
b. **Consumers.** If you are a consumer, you keep every right consumer law gives you that cannot be waived by
   contract (in Brazil, Law 8,078/1990; elsewhere, for example, statutory rights in the EU or UK). Sections 5, 7, 10,
   11 and 12 apply only as far as that law allows.
c. **Whole agreement.** This agreement, is the whole agreement about Dylem.
d. **Severability.** If a part is unenforceable, it is reduced to the most the law allows, and the rest stays in force.
e. **Changes.** We may update these terms; for material changes we will email you at least 30 days in advance, and you
   may cancel before they apply.
f. **Assignment.** You may not assign this agreement without our written consent; we may assign it to a successor.
g. **Contact.** dylemofficial@gmail.com
h. **Language.** These terms are written in English; where the law requires a Portuguese version, it prevails in Brazil.
