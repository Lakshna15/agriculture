import { expect, test, type Page } from '@playwright/test'

import {
  addProductThroughUi,
  cardTitled,
  createFarmThroughUi,
  daysFromToday,
  newPerson,
  registerThroughUi,
  section,
  uniqueEmail,
} from './support.ts'

// Walks both user flows on the real application and saves a screenshot of each
// screen into ../screenshots/application. Run with `npm run screenshots`; it is
// not part of the test suite.

const SCREENSHOT_DIRECTORY = '../screenshots/application'
const FARM_NAME = 'Eno River Farm'
const PRODUCT = 'Sweet Potatoes'
const EVENT_TITLE = 'Fall Harvest Farm Tour'
const MISSING_CROP = 'Bok Choy'
const CUSTOMER_LOCATION = { latitude: '35.995', longitude: '-78.902' }

async function capture(page: Page, name: string) {
  await page.screenshot({ path: `${SCREENSHOT_DIRECTORY}/${name}.png`, fullPage: true })
}

async function fillLocation(page: Page) {
  await page.getByLabel('Latitude', { exact: true }).fill(CUSTOMER_LOCATION.latitude)
  await page.getByLabel('Longitude', { exact: true }).fill(CUSTOMER_LOCATION.longitude)
}

test('capture the application screens', async ({ browser }) => {
  test.setTimeout(180_000)
  const visitor = await newPerson(browser)
  const farmer = await newPerson(browser)
  const customer = await newPerson(browser)

  await visitor.goto('/')
  await capture(visitor, '01-home')
  await visitor.goto('/register')
  await capture(visitor, '02-register')

  await registerThroughUi(farmer, {
    name: 'Daniel Ortiz',
    email: uniqueEmail('screens-farmer'),
    role: 'FARMER',
  })
  await capture(farmer, '03-farmer-dashboard-empty')
  await createFarmThroughUi(farmer, {
    name: FARM_NAME,
    address: '410 River Road',
    city: 'Durham',
    zipCode: '27705',
    latitude: '35.9940',
    longitude: '-78.8986',
  })
  await addProductThroughUi(farmer, { name: PRODUCT, price: '2.50', unit: 'LB', quantity: '40' })
  await addProductThroughUi(farmer, { name: 'Collard Greens', price: '3.00', unit: 'BUNCH', quantity: '15' })
  await capture(farmer, '04-farmer-farm-and-products')

  await farmer.goto('/farmer/events')
  await farmer.getByRole('button', { name: 'Create Farm Event' }).click()
  await farmer.getByLabel('Event title', { exact: true }).fill(EVENT_TITLE)
  await farmer.getByLabel('Type of event', { exact: true }).selectOption('FARM_TOUR')
  await farmer.getByLabel('Event date', { exact: true }).fill(daysFromToday(9))
  await farmer.getByLabel('Start time', { exact: true }).fill('10:00')
  await farmer.getByLabel('End time', { exact: true }).fill('12:00')
  await farmer.getByLabel('Price per person', { exact: true }).fill('6.00')
  await farmer.getByLabel('Capacity', { exact: true }).fill('20')
  await farmer.getByRole('button', { name: 'Create event' }).click()
  await expect(farmer.getByText(`${EVENT_TITLE} has been created.`)).toBeVisible()
  await capture(farmer, '05-farmer-farm-events')

  await registerThroughUi(customer, {
    name: 'Maya Brooks',
    email: uniqueEmail('screens-customer'),
    role: 'CUSTOMER',
  })
  await fillLocation(customer)
  await customer.getByLabel('Radius', { exact: true }).selectOption({ label: '10 miles' })
  await customer.getByRole('button', { name: 'Search', exact: true }).click()
  await expect(customer.getByText('2 products within 10 miles')).toBeVisible()
  await capture(customer, '06-customer-product-search')

  const result = cardTitled(customer, PRODUCT, section(customer, 'Search results'))
  await result.getByRole('button', { name: `Reserve ${PRODUCT}` }).click()
  await result.getByLabel('Quantity (lb)').fill('5')
  await result.getByRole('button', { name: 'Confirm reservation' }).click()
  await expect(result.getByRole('status')).toContainText('Reserved 5 lb')
  await capture(customer, '07-customer-product-reserved')

  await customer.goto('/customer/experiences')
  await fillLocation(customer)
  await customer.getByRole('button', { name: 'Search', exact: true }).click()
  await expect(cardTitled(customer, EVENT_TITLE, section(customer, 'Farm experiences found'))).toBeVisible()
  await capture(customer, '08-customer-farm-experiences')

  await customer.goto('/customer')
  await customer.getByLabel('Search term').fill('bok choy')
  await fillLocation(customer)
  await customer.getByRole('button', { name: 'Search', exact: true }).click()
  await expect(customer.getByText('No nearby farms currently have this crop.')).toBeVisible()
  await capture(customer, '09-customer-empty-search-request-crop')

  await customer.getByRole('link', { name: 'Request this crop' }).click()
  await customer.getByLabel('Quantity', { exact: true }).fill('2')
  await customer.getByLabel('Unit', { exact: true }).selectOption('BUNCH')
  await capture(customer, '10-customer-crop-request-form')
  await customer.getByRole('button', { name: 'Request this crop' }).click()
  await expect(customer.getByText(`Your request for ${MISSING_CROP} has been sent.`)).toBeVisible()
  await capture(customer, '11-customer-crop-request-sent')

  await farmer.goto('/farmer/grow-on-demand')
  const demand = cardTitled(farmer, MISSING_CROP, section(farmer, 'Local demand'))
  await expect(demand).toContainText('1 customer interested')
  await capture(farmer, '12-farmer-local-demand')
  await demand.getByRole('button', { name: `Create grow offer for ${MISSING_CROP}` }).click()
  await farmer.getByLabel('Expected quantity', { exact: true }).fill('30')
  await farmer.getByLabel('Estimated price', { exact: true }).fill('2.75')
  await farmer.getByLabel('Planting date', { exact: true }).fill(daysFromToday(5))
  await farmer.getByLabel('Expected harvest date', { exact: true }).fill(daysFromToday(60))
  await farmer.getByLabel('Minimum customers', { exact: true }).fill('1')
  await capture(farmer, '13-farmer-grow-offer-form')
  await farmer.getByRole('button', { name: 'Create offer' }).click()
  await expect(farmer.getByText(`Your grow offer for ${MISSING_CROP} is open for commitments.`)).toBeVisible()

  // The assignment improvement: the customer who asked is told.
  await customer.goto('/notifications')
  await expect(customer.getByText(`${FARM_NAME} is offering to grow ${MISSING_CROP}, which you asked for.`, { exact: false })).toBeVisible()
  await capture(customer, '14-customer-offer-available-notification')

  await customer.getByRole('link', { name: 'Browse grow offers' }).click()
  await fillLocation(customer)
  await customer.getByRole('button', { name: 'Search', exact: true }).click()
  const offer = cardTitled(customer, MISSING_CROP, section(customer, 'Grow offers found'))
  await offer.getByRole('button', { name: `Join grow offer for ${MISSING_CROP}` }).click()
  await offer.getByLabel('Quantity (bunch)').fill('2')
  await offer.getByRole('button', { name: 'Commit', exact: true }).click()
  await expect(offer.getByText('Confirmed', { exact: true })).toBeVisible()
  await capture(customer, '15-customer-joined-grow-offer')

  await farmer.goto('/farmer/grow-on-demand')
  await cardTitled(farmer, MISSING_CROP, section(farmer, 'Your grow offers'))
    .getByRole('link', { name: `Crop journey for ${MISSING_CROP}` })
    .click()
  await farmer.getByLabel('Stage', { exact: true }).selectOption('PLANTED')
  await farmer.getByLabel('Message', { exact: true }).fill('Seedlings are in and the beds are watered.')
  await farmer.getByRole('button', { name: 'Post Crop Update' }).click()
  await expect(farmer.getByText('Your update has been posted and committed customers have been notified.')).toBeVisible()
  await capture(farmer, '16-farmer-crop-update-posted')

  await customer.goto('/notifications')
  await expect(customer.getByText(`${FARM_NAME} posted an update`, { exact: false })).toBeVisible()
  await capture(customer, '17-customer-notifications')

  await customer.goto('/customer/grow-offers')
  await cardTitled(customer, MISSING_CROP, section(customer, 'My commitments'))
    .getByRole('link', { name: `View crop journey for ${MISSING_CROP}` })
    .click()
  await expect(section(customer, 'Crop journey')).toContainText('Seedlings are in')
  await capture(customer, '18-customer-crop-journey')

  await customer.goto('/customer/reservations')
  await expect(cardTitled(customer, PRODUCT, section(customer, 'Product reservations'))).toBeVisible()
  await capture(customer, '19-customer-reservations')

  await farmer.goto('/farmer/reservations')
  await capture(farmer, '20-farmer-reservations')
})
