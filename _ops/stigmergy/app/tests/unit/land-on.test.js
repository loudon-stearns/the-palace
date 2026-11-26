import { describe, test, expect } from 'vitest';
import { sectionFromSearch, searchWithSection } from '../../src/lib/land-on.js';

describe('the section address in a scroll link', () => {
  test('reads &section=<id>', () => {
    expect(sectionFromSearch('?entry=Shop%2FKokoro.md&scroll=Kokoro&section=test-2026-11-25-rnbo-rainbow')).toBe('test-2026-11-25-rnbo-rainbow');
    expect(sectionFromSearch('?entry=Shop%2FKokoro.md&scroll=Kokoro')).toBeNull();
    expect(sectionFromSearch('?section=')).toBeNull();
    expect(sectionFromSearch('')).toBeNull();
  });
  test('sets and clears it, keeping the rest', () => {
    expect(searchWithSection('?entry=Shop%2FKokoro.md&scroll=Kokoro', 'test-a')).toBe('?entry=Shop%2FKokoro.md&scroll=Kokoro&section=test-a');
    expect(searchWithSection('?entry=X.md&scroll=X&section=old', 'new')).toBe('?entry=X.md&scroll=X&section=new');
    expect(searchWithSection('?entry=X.md&scroll=X&section=old', null)).toBe('?entry=X.md&scroll=X');
    expect(searchWithSection('?section=old', null)).toBe('');
  });
});
