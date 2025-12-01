# UI Style Guide: FemCare AI (Mimicking 21st.dev Style)

## 1. Design Philosophy
We want to mimic the **"Clean, Modern, Minimalist"** aesthetic of 21st.dev / Magic UI, but adapted for a warm, intimate healthcare context.
- **Vibe**: Trustworthy, Warm, Safe, Professional yet Approachable.
- **Architecture Constraint**: Do NOT install new libraries. Use standard React + Tailwind CSS utility classes to achieve the look.

## 2. Color Palette (Tailwind Classes)
Instead of cold blues/grays, use these warm tones:
- **Backgrounds**: `bg-[#F7F5F2]` (Warm Off-white) instead of pure white.
- **Cards/Panels**: `bg-white` with `border-[#E5E0D8]` (Warm light gray border).
- **Primary Action**: `bg-[#E88D87]` (Soft Coral/Pink) -> Hover: `hover:bg-[#D67C76]`.
- **Text**:
  - Headings: `text-[#4A4A4A]` (Soft Charcoal).
  - Body: `text-[#6B6B6B]` (Warm Gray).
  - Accents: `text-[#E88D87]`.

## 3. UI Component Specs (The "21st.dev Look")

### A. Containers & Cards
- **Borders**: Always use thin, subtle borders. `border border-stone-200`.
- **Shadows**: Soft, diffused shadows. `shadow-sm` or `shadow-[0_2px_8px_rgba(0,0,0,0.04)]`.
- **Radius**: Friendly rounded corners. Use `rounded-2xl` for cards, `rounded-xl` for inner elements.

### B. Chat Interface (The Core)
- **Message Bubbles**:
  - **AI (Nutritionist)**: `bg-white border border-stone-100 shadow-sm text-stone-700`.
  - **User**: `bg-[#E88D87] text-white shadow-sm`.
- **Input Area**:
  - Floating style. `bg-white/80 backdrop-blur-md border border-stone-200 shadow-lg rounded-full`.
  - Focus state: `ring-2 ring-[#E88D87]/20 border-[#E88D87]`.

### C. Typography
- Use standard Sans-serif (Inter or system font), but keep `tracking-tight` (letter-spacing) for headings to look modern.
- Line height: `leading-relaxed` for readability.

## 4. Coding Rules for Claude
1. **Implementation**: Write the CSS directly in Tailwind classes. Do not assume `framer-motion` exists unless I say so.
2. **Icons**: Use `lucide-react` if available, otherwise use inline SVGs.
3. **Simplicity**: Focus on the *visual* layout. Keep the logic simple for now.