export interface Category {
  id: number
  name: string
  slug: string
  description: string
  sort_order: number
  products_count: number
  seo_title: string
  seo_description: string
}

export interface Series {
  id: number
  name: string
  slug: string
  categories: string[]
  description: string
  sort_order: number
  products_count: number
  seo_title: string
  seo_description: string
}

export interface ProductImage {
  id: number
  url: string
  alt: string
  width: number
  height: number
  sort_order: number
}

export interface ProductSpec {
  group: string
  name: string
  value: string
  sort_order: number
}

export interface ProductDocument {
  id: number
  title: string
  kind: string
  kind_display: string
  url: string
  sort_order: number
}

export interface ProductListItem {
  id: number
  name: string
  short_name: string
  product_type: string
  slug: string
  sku: string
  short_description: string
  categories: string[]
  series: string | null
  series_name: string | null
  image: { url: string; alt: string; width: number; height: number } | null
  detail_url: string
}

export interface ProductDetail extends ProductListItem {
  description: string
  category_names: string[]
  specs: ProductSpec[]
  images: ProductImage[]
  documents: ProductDocument[]
  seo_title: string
  seo_description: string
}

export interface Paginated<T> {
  count: number
  next: string | null
  previous: string | null
  results: T[]
}
